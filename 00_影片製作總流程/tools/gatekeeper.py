#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gatekeeper.py — 交片證據硬鎖驗收程式（只用 Python 內建功能，完全免費）

白話使用說明書
--------------
這支程式幫你檢查「做影片的 AI 有沒有交出證據」。它不看 AI 說了什麼，
只看資料夾裡的檔案在不在、有沒有填完。少一樣就退回，不准排程、不准發布。

一支影片一個資料夾，裡面應該有：
  kickoff_receipt.md      開工回條
  reference_breakdown.md  參考拆解（有參考網址時必交，也可以是 .json）
  sample_30s.mp4          30 秒樣片（或 sample.* 開頭的影片）
  final.mp4               完整版影片（或 final.* 開頭的影片）
  screenshots/            時間點截圖（或 evidence_screenshots/）
  delivery_checklist.md   交片證據清單
  qa_report.json          驗片結果（或 qa_pass.txt）

用法：
  1. 一鍵產生空白模板：
     python3 gatekeeper.py --init-templates ./第001支影片
  2. 審 30 秒樣片：
     python3 gatekeeper.py --project-dir ./第001支影片 --mode sample
  3. 審完整版（有參考網址時加上 --require-ref）：
     python3 gatekeeper.py --project-dir ./第001支影片 --mode final --require-ref

結果：
  全部通過 → 印出 PASS，寫出 GATEKEEPER_PASS.txt，結束代碼 0
  任何一項不過 → 列出缺少的原因，印出 REJECTED（退回：證據不齊，禁止排程與發布），結束代碼 1
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import sys

PASS_FILE = "GATEKEEPER_PASS.txt"
IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")
VIDEO_EXTS = (".mp4", ".mov", ".webm", ".mkv", ".m4v")
MIN_IMAGE_BYTES = 5 * 1024
DEFAULT_MIN_SHOTS = {"sample": 4, "final": 6}

# 模板裡的提示文字，留著就代表還沒填
PLACEHOLDER_PATTERNS = [
    r"待填", r"TODO", r"TBD", r"請填寫", r"尚未填寫", r"<填寫", r"【填寫",
]
EMPTY_VALUES = {"", "-", "—", "無", "n/a", "na", "?", "？", "...", "…"}


def read_text(path):
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        return f.read()


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def split_sections(text):
    """依 Markdown 標題切成 [(標題, 內容)]。"""
    sections = []
    title = ""
    buf = []
    for line in text.splitlines():
        if re.match(r"^\s{0,3}#{1,6}\s+", line):
            sections.append((title, "\n".join(buf)))
            title = re.sub(r"^\s{0,3}#{1,6}\s+", "", line).strip()
            buf = []
        else:
            buf.append(line)
    sections.append((title, "\n".join(buf)))
    return sections


def clean_line(line):
    s = line.strip()
    s = re.sub(r"^[-*+]\s+", "", s)
    s = re.sub(r"^\d+[.)、]\s*", "", s)
    s = re.sub(r"^\[[ xX]\]\s*", "", s)
    return s.strip()


def is_placeholder(s):
    return any(re.search(p, s, flags=re.IGNORECASE) for p in PLACEHOLDER_PATTERNS)


def meaningful_lines(body):
    """回傳真正有內容的行（去掉空白、表格分隔線、只剩欄位名稱的行）。"""
    out = []
    for raw in body.splitlines():
        s = clean_line(raw)
        if not s or s.startswith("<!--") or s.startswith(">"):
            continue
        if s.startswith("（") and s.endswith("）"):
            continue  # 模板裡括號內的說明文字不算填寫內容
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in cells):
                continue
            out.append(("table", cells, s))
            continue
        # 「欄位名稱：」後面沒東西 → 沒填
        m = re.match(r"^(.*?)[：:]\s*(.*)$", s)
        if m and not m.group(2).strip():
            continue
        if m and m.group(2).strip().lower() in EMPTY_VALUES:
            continue
        # 「錯在哪：｜不能這樣做：｜怎樣做才更好：」這種每個欄位都空白
        parts = re.split(r"[｜|]", s)
        if len(parts) > 1:
            vals = []
            for p in parts:
                mm = re.match(r"^.*?[：:]\s*(.*)$", p.strip())
                vals.append(mm.group(1).strip() if mm else p.strip())
            if all(v == "" for v in vals):
                continue
        if s.lower() in EMPTY_VALUES:
            continue
        out.append(("text", None, s))
    return out


def table_filled_rows(lines):
    rows = [cells for kind, cells, _ in lines if kind == "table"]
    if not rows:
        return 0
    filled = 0
    for cells in rows[1:]:  # 第一列是表頭
        rest = cells[1:] if cells and re.fullmatch(r"\d+", cells[0]) else cells
        if any(c and c.lower() not in EMPTY_VALUES for c in rest):
            filled += 1
    return filled


def find_section(sections, keywords):
    for title, body in sections:
        if any(k in title for k in keywords):
            return title, body
    return None


def check_kickoff(pdir, errors, checked):
    path = os.path.join(pdir, "kickoff_receipt.md")
    if not os.path.isfile(path):
        errors.append("缺少開工回條 kickoff_receipt.md（鐵律 1：開工前要先讀鐵律與錯誤紀錄，並交出開工回條）")
        return
    checked.append(path)
    text = read_text(path)
    if not text.strip():
        errors.append("開工回條 kickoff_receipt.md 是空的")
        return
    sections = split_sections(text)

    old = find_section(sections, ["舊錯", "錯誤修正紀錄", "錯誤紀錄"])
    if old is None:
        errors.append("開工回條缺少「已讀鐵律與舊錯紀錄」區塊（鐵律 1：第一則訊息要逐字貼出最新舊錯）")
    else:
        lines = meaningful_lines(old[1])
        if not lines:
            errors.append("開工回條的「舊錯紀錄」區塊沒有填（要逐字貼出最新舊錯，證明真的有讀）")
        for _, _, s in lines:
            if is_placeholder(s):
                errors.append(f"開工回條的「舊錯紀錄」還留著模板提示文字：{s[:40]}")
                break

    concl = find_section(sections, ["套用", "結論"])
    if concl is None:
        errors.append("開工回條缺少「本次要套用的分析結論與秒數對照」區塊（鐵律 3）")
    else:
        lines = meaningful_lines(concl[1])
        has_table = any(kind == "table" for kind, _, _ in lines)
        if has_table:
            if table_filled_rows(lines) == 0:
                errors.append("開工回條的「套用結論與秒數對照」表格一列都沒填（鐵律 3：要寫出照哪幾條結論做、落到第幾秒）")
            else:
                for cells in [c for k, c, _ in lines if k == "table"][1:]:
                    if not any(cells):
                        continue
                    if any(is_placeholder(c) for c in cells):
                        errors.append("開工回條的「套用結論與秒數對照」還留著模板提示文字")
                        break
                    if len(cells) >= 3 and not cells[2]:
                        errors.append("開工回條的「套用結論與秒數對照」有結論沒寫落到第幾秒（鐵律 3）")
                        break
        elif not lines:
            errors.append("開工回條的「套用結論與秒數對照」沒有填（鐵律 3）")
        else:
            joined = " ".join(s for _, _, s in lines)
            if not re.search(r"\d+\s*(秒|s\b)|\d{1,2}:\d{2}", joined):
                errors.append("開工回條的「套用結論」沒有寫落到第幾秒（鐵律 3：各自落到第幾秒）")

    for _, _, s in meaningful_lines(text):
        if is_placeholder(s):
            errors.append(f"開工回條還留著沒填的模板提示文字：{s[:40]}")
            break


TIME_RE = re.compile(r"\d{1,2}:\d{2}(?::\d{2})?|\"(?:start|start_sec|start_time|time|timestamp|timecode)\"\s*:\s*\"?\d", re.IGNORECASE)


def ref_required(pdir, flag):
    if flag:
        return True, "有加 --require-ref"
    for marker in ("REQUIRE_REF", "require_ref.txt", "參考拆解要求.txt"):
        if os.path.exists(os.path.join(pdir, marker)):
            return True, f"資料夾內有 {marker}"
    kick = os.path.join(pdir, "kickoff_receipt.md")
    if os.path.isfile(kick):
        t = read_text(kick)
        if re.search(r"(需要參考拆解|參考拆解[：:]\s*(需要|必交|是)|require[_ -]?ref\s*[：:=]\s*(true|yes|是))", t, re.IGNORECASE):
            return True, "開工回條寫明需要參考拆解"
    return False, ""


def check_reference(pdir, flag, errors, checked):
    needed, why = ref_required(pdir, flag)
    candidates = []
    for name in sorted(os.listdir(pdir)):
        low = name.lower()
        if (low.startswith("reference_breakdown") or low.startswith("ref_breakdown") or name.startswith("參考拆解")) \
                and low.endswith((".md", ".json", ".txt")):
            candidates.append(os.path.join(pdir, name))
    if not needed and not candidates:
        return
    if not candidates:
        errors.append(f"缺少參考拆解檔 reference_breakdown.md 或 .json（{why}；鐵律 2：參考先拆、交證據）")
        return
    ok_any = False
    for path in candidates:
        if os.path.getsize(path) == 0:
            errors.append(f"參考拆解檔 {os.path.basename(path)} 是空的")
            continue
        text = read_text(path)
        if path.lower().endswith(".json"):
            try:
                data = json.loads(text)
                if not data:
                    errors.append(f"參考拆解檔 {os.path.basename(path)} 沒有內容")
                    continue
            except ValueError:
                errors.append(f"參考拆解檔 {os.path.basename(path)} 不是有效的 JSON")
                continue
        if not TIME_RE.search(text):
            errors.append(f"參考拆解檔 {os.path.basename(path)} 沒有時間點證據（鐵律 2：要寫出做法出現在第幾分幾秒）")
            continue
        if any(is_placeholder(clean_line(l)) for l in text.splitlines() if clean_line(l)):
            errors.append(f"參考拆解檔 {os.path.basename(path)} 還留著沒填的模板提示文字")
            continue
        ok_any = True
        checked.append(path)
    if not ok_any and not any("參考拆解" in e for e in errors):
        errors.append("參考拆解檔不合格")


def find_videos(pdir, prefixes):
    found = []
    for name in sorted(os.listdir(pdir)):
        low = name.lower()
        if low.endswith(VIDEO_EXTS) and any(low.startswith(p) for p in prefixes):
            found.append(os.path.join(pdir, name))
    return found


def check_video(pdir, mode, errors, checked):
    if mode == "sample":
        vids = find_videos(pdir, ("sample",))
        label = "30 秒樣片（sample_30s.mp4 或 sample.*）"
    else:
        vids = find_videos(pdir, ("final", "完整版", "完整片"))
        label = "完整版影片（final.mp4 或 final.*）"
    if not vids:
        errors.append(f"缺少 {label}")
        return
    good = [v for v in vids if os.path.getsize(v) > 0]
    if not good:
        errors.append(f"{label}檔案大小是 0，可能是壞檔或沒輸出成功")
        return
    checked.extend(good)


def image_ok(path):
    try:
        if os.path.getsize(path) <= MIN_IMAGE_BYTES:
            return False
        with open(path, "rb") as f:
            head = f.read(12)
    except OSError:
        return False
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return True
    if head.startswith(b"\xff\xd8\xff"):
        return True
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return True
    return False


def check_screenshots(pdir, mode, minimum, errors, checked):
    dirs = [os.path.join(pdir, d) for d in ("screenshots", "evidence_screenshots")]
    dirs = [d for d in dirs if os.path.isdir(d)]
    if not dirs:
        errors.append(f"缺少截圖資料夾 screenshots/（或 evidence_screenshots/）；{mode_name(mode)}至少要 {minimum} 張時間點截圖")
        return
    valid, invalid = [], []
    for d in dirs:
        for name in sorted(os.listdir(d)):
            p = os.path.join(d, name)
            if not os.path.isfile(p) or not name.lower().endswith(IMAGE_EXTS):
                continue
            (valid if image_ok(p) else invalid).append(p)
    if len(valid) < minimum:
        msg = f"時間點截圖不夠：有效截圖 {len(valid)} 張，{mode_name(mode)}至少要 {minimum} 張（每張要大於 5KB，而且是真的圖片檔）"
        if invalid:
            msg += f"；另有 {len(invalid)} 張不合格（太小或不是圖片）"
        errors.append(msg)
    checked.extend(valid)


def mode_name(mode):
    return "樣片模式" if mode == "sample" else "完整版模式"


def check_checklist(pdir, errors, checked):
    path = os.path.join(pdir, "delivery_checklist.md")
    if not os.path.isfile(path):
        errors.append("缺少交片證據清單 delivery_checklist.md（鐵律 5：沒清單直接退回）")
    else:
        checked.append(path)
        text = read_text(path)
        boxes = re.findall(r"^\s*(?:[-*+]|\d+[.)])?\s*\[([ xX])\]", text, flags=re.MULTILINE)
        if not boxes:
            errors.append("交片證據清單 delivery_checklist.md 裡沒有任何勾選項目 [ ]／[x]")
        unchecked = sum(1 for b in boxes if b == " ")
        if unchecked:
            errors.append(f"交片證據清單還有 {unchecked} 項沒有打勾 [ ]（全部做到才能改成 [x]）")
        if "screenshots/" not in text and "evidence_screenshots/" not in text:
            errors.append("交片證據清單沒有附截圖路徑（鐵律 5：每項要附帶時間點截圖證明）")

    qa_files = []
    for root, dirs, files in os.walk(pdir):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in files:
            low = name.lower()
            if low in ("qa_report.json", "qa_pass.txt") or (low.startswith("qa_") and low.endswith((".json", ".txt"))):
                qa_files.append(os.path.join(root, name))
    if not qa_files:
        errors.append("缺少驗片結果檔 qa_report.json 或 qa_pass.txt（鐵律 7：完成要先驗證）")
        return
    passed = []
    for q in qa_files:
        t = read_text(q)
        if q.lower().endswith(".json"):
            try:
                data = json.loads(t)
            except ValueError:
                continue
            if json_says_pass(data):
                passed.append(q)
        else:
            if re.search(r"\bPASS\b", t) and not re.search(r"\bFAIL\b", t):
                passed.append(q)
    if not passed:
        errors.append("驗片結果檔沒有標示 PASS（或結果是 FAIL），不能交片")
    checked.extend(passed)


def json_says_pass(data):
    """JSON 裡有 status/result/overall 等欄位為 PASS，或 passed 為 true，且沒有任何 FAIL。"""
    found_pass = False
    found_fail = False

    def walk(x, key=""):
        nonlocal found_pass, found_fail
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, str(k).lower())
        elif isinstance(x, list):
            for v in x:
                walk(v, key)
        elif isinstance(x, bool):
            if key in ("passed", "pass", "ok", "success"):
                if x:
                    found_pass = True
                else:
                    found_fail = True
        elif isinstance(x, str):
            s = x.strip().upper()
            if key in ("status", "result", "overall", "verdict", "summary", "qa_result") or key == "":
                if s == "PASS" or s.startswith("PASS"):
                    found_pass = True
                if s == "FAIL" or s.startswith("FAIL"):
                    found_fail = True
    walk(data)
    return found_pass and not found_fail


TEMPLATES = {}

TEMPLATES["kickoff_receipt.md"] = """# 開工回條

## 基本資料
- 影片編號：
- 影片類型：長片／Shorts
- 製作 AI：
- 開工日期：

## 一、已讀鐵律與舊錯紀錄（逐字貼出最新 3 條）
1. 錯在哪：｜不能這樣做：｜怎樣做才更好：
2. 錯在哪：｜不能這樣做：｜怎樣做才更好：
3. 錯在哪：｜不能這樣做：｜怎樣做才更好：
（如果錯誤紀錄還沒有 3 條，就寫「目前紀錄只有 N 條」，並逐字貼出全部。）

## 二、參考片拆解證據（業主／使用者有給參考時必填）
- 參考網址：
- 拆解檔：reference_breakdown.md
- 前 3 秒破題做法：時間點 00:00–00:03｜做法：
- 前 30 秒留人做法：時間點 00:03–00:30｜做法：
- 段落推進：時間點 ｜做法：
- 逐字稿重點：
- 畫面做法（角色動作／互動／標註／封面公式）：時間點 ｜做法：
（沒有給參考網址時，寫「本次沒有參考網址」。）

## 三、本次要套用的分析結論與秒數對照
| 編號 | 分析結論 | 落到成品第幾秒 | 具體怎麼做 |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |

## 四、額度回報
- 剩餘額度：
- 預計生成段數與秒數：
- 使用的免費工具：

## 五、來源標示
- 業主／使用者親口說的：
- 轉貼其他 AI 的：
- 自己推論的：
- 有沒有規則衝突要先問：沒有／有（寫出衝突內容）
"""

TEMPLATES["delivery_checklist.md"] = """# 交片證據清單

- 影片編號：
- 交件類型：30 秒樣片／完整版
- 製作 AI：
- 交件日期：

## 檢查項目（做到才打勾）
- [ ] 開工回條 kickoff_receipt.md 已填完，並貼出舊錯紀錄
- [ ] 參考拆解已交，含時間點、結構、逐字稿重點、畫面做法
- [ ] 本次套用的每條分析結論，都能在成品對應秒數找到
- [ ] 30 秒樣片已交，且樣片已通過審核（完整版才需要勾這一項）
- [ ] 時間點截圖已放進 screenshots/，每張檔名寫出時間點
- [ ] 驗片程式已跑，結果為 PASS，結果檔已附上
- [ ] 沒有重複使用同一張圖片或同一段原片片段
- [ ] 能用影片講的段落都用影片，沒有用圖片代替
- [ ] 畫面只燒頻道主語言硬字幕，24 國語言 CC 已準備
- [ ] 人聲最大，音樂與音效沒有蓋過人聲
- [ ] 沒有自己少做步驟或換簡單做法；有改做法的已取得業主／使用者批准
- [ ] 額度已回報：剩餘額度、段數、秒數

## 時間點截圖對照
| 檢查項目 | 時間點 | 截圖路徑 |
| --- | --- | --- |
| 開場前 3 秒 | 00:02 | screenshots/00m02s_開場.png |
|  |  |  |
|  |  |  |

## 驗片結果
- 驗片程式：scripts/full_video_qa.py
- 結果檔：qa_report.json
- 結果：PASS／FAIL

## 額度回報
- 剩餘額度：
- 實際生成段數與秒數：
- 重新生成次數與原因：

## 驗證狀態
- 已實際驗證／還沒驗證：（只能二選一，如實填）
"""

TEMPLATES["error_log.md"] = """# 錯誤修正紀錄

> 每次犯錯就在最上面新增一筆。每次開工先讀這份，並把最新 3 條逐字貼進開工回條。

## （日期）｜影片編號：｜階段：樣片／完整版
- 錯在哪：
- 不能這樣做：
- 怎樣做才更好：
- 下次怎麼確認沒有重犯（要看哪個證據）：
"""

TEMPLATES["reference_breakdown.md"] = """# 參考拆解

- 參考網址：

## 結構
- 前 3 秒破題：時間點 ｜做法：
- 前 30 秒留人：時間點 ｜做法：
- 段落推進：時間點 ｜做法：

## 逐字稿重點
- 

## 畫面做法
- 角色動作：時間點 ｜做法：
- 角色互動：時間點 ｜做法：
- 畫面上的標註：時間點 ｜做法：
- 封面公式：
"""


def init_templates(target):
    os.makedirs(target, exist_ok=True)
    os.makedirs(os.path.join(target, "screenshots"), exist_ok=True)
    made, skipped = [], []
    for name, content in TEMPLATES.items():
        p = os.path.join(target, name)
        if os.path.exists(p):
            skipped.append(name)
            continue
        with open(p, "w", encoding="utf-8") as f:
            f.write(content)
        made.append(name)
    print(f"已在 {target} 準備好模板。")
    if made:
        print("新增：" + "、".join(made) + "、screenshots/")
    if skipped:
        print("已存在、沒有覆蓋：" + "、".join(skipped))
    print("提醒：空白模板不會通過驗收，要全部填完、清單全部打勾才行。")
    return 0


def main():
    ap = argparse.ArgumentParser(description="交片證據硬鎖驗收程式（只用 Python 內建功能）")
    ap.add_argument("--project-dir", help="這一支影片的資料夾")
    ap.add_argument("--mode", choices=["sample", "final"], default="sample", help="sample＝審 30 秒樣片；final＝審完整版")
    ap.add_argument("--require-ref", action="store_true", help="要求交出參考拆解檔")
    ap.add_argument("--output-pass", help="通過證明要寫到哪裡（預設：資料夾內的 GATEKEEPER_PASS.txt）")
    ap.add_argument("--min-screenshots", type=int, help="最少截圖張數（預設：樣片 4 張、完整版 6 張）")
    ap.add_argument("--init-templates", metavar="目標資料夾", help="一鍵產生空白模板")
    args = ap.parse_args()

    if args.init_templates:
        return init_templates(args.init_templates)

    if not args.project_dir:
        ap.error("請用 --project-dir 指定影片資料夾，或用 --init-templates 產生模板")

    pdir = os.path.abspath(args.project_dir)
    pass_path = os.path.abspath(args.output_pass) if args.output_pass else os.path.join(pdir, PASS_FILE)
    errors, checked = [], []

    if not os.path.isdir(pdir):
        errors.append(f"找不到影片資料夾：{args.project_dir}")
    else:
        minimum = args.min_screenshots if args.min_screenshots is not None else DEFAULT_MIN_SHOTS[args.mode]
        check_kickoff(pdir, errors, checked)
        check_reference(pdir, args.require_ref, errors, checked)
        check_video(pdir, args.mode, errors, checked)
        check_screenshots(pdir, args.mode, minimum, errors, checked)
        check_checklist(pdir, errors, checked)

    if errors:
        # 舊的通過證明不能留著，避免拿以前的通過證明混過去
        if os.path.isfile(pass_path):
            os.remove(pass_path)
        print(f"驗收模式：{mode_name(args.mode)}")
        print(f"共有 {len(errors)} 項不合格：")
        for i, e in enumerate(errors, 1):
            print(f"  {i}. {e}")
        print("REJECTED（退回：證據不齊，禁止排程與發布）")
        return 1

    now = datetime.datetime.now().astimezone()
    lines = [
        "GATEKEEPER PASS（證據齊全）",
        f"執行時間：{now.strftime('%Y-%m-%d %H:%M:%S %Z%z')}",
        f"驗收模式：{mode_name(args.mode)}",
        f"影片資料夾：{os.path.basename(pdir)}",
        "",
        "已驗收檔案清單（SHA-256）：",
    ]
    for p in checked:
        lines.append(f"- {os.path.relpath(p, pdir)}  {os.path.getsize(p)} bytes  {sha256_of(p)}")
    lines += [
        "",
        "提醒：程式通過只代表證據齊全。內容是否照分析結論做、畫面品質好不好，仍要由品管 AI（黑臉審核員）看過才能排程或發布。",
    ]
    out = "\n".join(lines) + "\n"
    os.makedirs(os.path.dirname(pass_path) or ".", exist_ok=True)
    with open(pass_path, "w", encoding="utf-8") as f:
        f.write(out)
    print(out, end="")
    print(f"已寫入：{pass_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
