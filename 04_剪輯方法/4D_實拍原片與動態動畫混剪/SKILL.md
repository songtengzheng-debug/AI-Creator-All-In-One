# 原片＋動畫混剪 Skill｜中文時事頻道專屬製作手冊（16:9 長片＋9:16 Shorts）

> **一句話目的**：把真實新聞／檔案原片與動態地圖、數據圖表、AI 補鏡或合規程式動畫無縫混剪成一支零版權雷、色彩聲音統一、節奏緊湊的中文時事解說影片。

---

## 一、白話使用說明書（AI 與完全沒碰過 AI 的人都看得懂）

### 1. 什麼時候用這一份？
- 當你要為**中文時事頻道**製作**真實原片＋動畫混剪**的長片（16:9）或 Shorts（9:16），例如國際新聞拆解、地緣政治、財經數據、軍事動態、歷史背景回顧。
- 若整支片完全不用真實原片（全 AI 生成），請改用本總倉庫裡的 `影片製作總流程`；若需要 3D 卡通程式動畫，**只能**照本總倉庫裡的 「3D 寫程式做 3D 動畫短片」 的做法。

### 2. 要先準備什麼？（輸入／輸出／免費工具）
- **輸入**：一份已經事實查核完畢的中文腳本（含日期、數字、引用來源）＋ 目標規格（16:9 長片 30fps 或 9:16 Shorts 30fps）。
- **輸出**：一支完成色彩對齊、四軌混音（-14 LUFS）、只燒繁體中文硬字幕、通過品管與零 Content ID 檢查的成品 MP4 ＋ 說明欄引用來源清單 ＋ 24 國語言 CC 字幕檔（清單實列 23 項，照實執行）。
- **只用免費工具（嚴禁花錢）**：
  1. 剪輯與量測：`FFmpeg` + `ffprobe`（指令全免費）或 `DaVinci Resolve` 免費版 / `CapCut` 免費版。
  2. 地圖與圖表：`Natural Earth` 公有底圖、`OpenStreetMap`（必署名）、`QGIS`、`Flourish` 免費版、`Datawrapper` 免費版、`Google Earth Studio`。
  3. 字幕與程式動畫：`whisper.cpp` 本地免費對時；若需程式動畫僅限 `Remotion` + `Three.js`（照 「3D 寫程式做 3D 動畫短片」）。

### 3. 照什麼順序做？（10 步不准跳）
1. 選題與事實查核 → 2. 素材盤點（逐句分有原片／無原片／圖解）→ 3. 版權決策樹過濾 → 4. 依配比表抓原片與排動畫 → 5. 產出對應類型動畫 → 6. 統一規格、四步色彩對齊與克制轉場 → 7. 四軌聲音分開處理並跑雙通 -14 LUFS → 8. 燒錄繁中硬字幕（誤差 ≤80 ms）→ 9. 跑 10 條品管清單（不合格只修該段）→ 10. 檢查合成揭露與來源標註、先傳「不公開」確認零版權聲明再排程公開。

### 4. 哪些常見錯誤絕對不要犯？（硬紅線）
- **嚴禁把 AI 生成畫面假裝成真實新聞現場，嚴禁深偽（Deepfake）真實人物臉孔或聲音**。
- **畫面零 AI 生成文字**：生圖／生影片提示詞不准寫看板、報紙、字幕文字；生成後每 0.5 秒抽幀檢查亂字，有就重生那一鏡。
- **同支影片禁止重複用同一段原片或同一張圖**；能用動態影片就不要用靜態圖片。
- **嚴禁使用舊式簡陋 HTML/SVG/GSAP 程式火柴人**。
- **中文時事頻道畫面只燒繁體中文硬字幕**（不疊英文、不雙語疊燒）；人聲永遠最大聲，音樂與環境音都不准蓋過人聲。
- **免費看 ≠ 免費商用**：禁止整站當無版權，每段原片必查單片授權；含 `NC`（非商業）或 `ND`（禁止改作）一律禁用。

### 5. 做完要交給哪裡？
- 成品先上傳 YouTube Studio 設為「不公開（Unlisted）」，等系統 Checks 跑完確認「零版權聲明（No issues found）」後，補齊說明欄來源標註、24 國語言 CC／多音軌與必要之合成內容揭露，再設定 **T-1 提前一天排程公開（Scheduled）**。

---

## 二、原片＋動畫混剪完整實戰流程（關鍵數字全部寫死）

### 步驟 1｜選題與事實查核
- 參考 3–5 支同賽道爆款（離群倍數 = 觀看數 ÷ 頻道中位數 ≥ 3x），先產出 5 個候選角度挑最強 1 個，下標前對照同行前 20 支標題避撞。
- 時事腳本裡每一個**日期、金額、百分比、地名、人名**必先對照原始公開來源查核，錯一個日期整個頻道公信力歸零。

### 步驟 2｜素材盤點（逐句建表）
在找任何素材前，先依腳本建立**六欄素材盤點表**，每句標清楚歸類：
| 時間碼 | 旁白重點 | 畫面分類（原片／地圖／圖表／AI補鏡／程式動畫） | 授權分級（S/A/B/C） | 來源網址與下載日 | 合成揭露需求（必勾／免勾） |
|---|---|---|---|---|---|

### 步驟 3｜版權／授權判斷決策樹（由最安全往下選）
1. **S 級（最安全・首選）— 聯邦公有領域／Public Domain／CC0**：
   - 來源：`NASA Image & Video Library`、`DVIDS`（美軍公開影像）、`NARA`（美國國家檔案館）、`Library of Congress`、`Internet Archive / Prelinger Archives`、`Natural Earth` 地圖底圖。
   - 必查細節：逐片確認 Rights 欄無第三方版權；避用獨立 NASA／軍徽 Logo 與暗示官方背書；**老檔案片一律靜音去原配樂**（原配樂常有獨立版權）。
2. **A 級（安全・免署名）— 免費商用圖庫**：
   - 來源：`Pexels`、`Pixabay`。
   - 必查細節：時事負面新聞避用含清晰可辨識路人正臉之素材；檢查畫面不含知名品牌商標／Logo。
3. **B 級（安全・必署名）— CC BY / ODbL**：
   - 來源：`Wikimedia Commons`（僅選 PD／CC0／CC BY，慎用 CC BY-SA）、`OpenStreetMap`（ODbL）。
   - 必查細節：說明欄與畫面角落必標作者、授權版本與原始網址；OSM 必標 `© OpenStreetMap contributors`。
4. **C 級（高風險・最後手段）— 新聞原片合理使用（Fair Use）**：
   - 僅限「評論、分析、新聞報導」且無法用 S/A/B 級替代時使用；**單段嚴格 ≤ 5 秒**、累計不超過全片 15%、必搭配深度原創旁白與視覺轉化（如框選、標註、並排對比），**絕不無解說連續播放原新聞**。
5. **一票否決（一律禁用）**：標有 `CC-NC`、`CC-ND`、無授權標示的商業媒體整段影片、付費圖庫浮水印片。

### 步驟 4｜原片與動畫配比規則（數字寫死）
| 規格 | 原片佔比 | 動畫佔比（地圖／圖表／AI 補鏡／程式） | 單段原片上限 | 視覺節奏（切點間隔） |
|---|---|---|---|---|
| **長片 16:9** | **45% – 60%** | **40% – 55%** | S/A/B 級建議 3–8 秒（最長 ≤12 秒）；C 級新聞原片 **≤5 秒** | 每 **3–6 秒** 必有切鏡、運鏡或疊加圖解變化 |
| **Shorts 9:16** | **35% – 50%** | **50% – 65%** | S/A/B 級建議 2–4 秒（最長 ≤6 秒）；C 級新聞原片 **≤3 秒** | 前 3 秒必有強反差鉤子；每 **1.5–3 秒** 必有視覺變化 |

- **什麼情況必須切進動畫？**（符合任一項就切動畫，不要硬找無關空景湊數）：
  1. 現場根本沒有合法原片（歷史事件、密室決策、海底電纜、太空軌道、戰區禁拍）。
  2. 抽象機制或關係（供應鏈流向、兵力部署路線、資金流、因果鏈）。
  3. 數字比較與趨勢（GDP、通膨、軍費、出口佔比）。
  4. 敏感災難／暴力／當事人畫面（用風格化示意或地圖取代真實血腥／隱私畫面，避免黃標與倫理問題）。

### 步驟 5｜動畫類型選擇（5 條免費路線，只為解釋旁白、不為裝飾）
1. **動態地圖（地緣／軍事／貿易首選）**：用 `Natural Earth`（公有領域）或 `OSM`（必標署名）搭 `QGIS`／`Flourish` 免費版／`Google Earth Studio`。**嚴禁讓 AI 憑空生成世界地圖或國界**（會畫錯領土與拼錯地名）。
2. **數據圖表動畫（經濟／民調首選）**：靜態快出用 `Datawrapper` 免費版、動態折線／排名變化用 `Flourish` 免費版；每張圖最多同時呈現 **3 個關鍵數字**，避免滿屏小字。
3. **AI 生成影片補鏡（缺現場動態時首選）**：用免費額度 AI 生片做氛圍／歷史／情境示意（非真實紀錄），採有限色盤與統一風格；**畫面零文字**，且若看起來像真實拍攝必勾 YouTube 合成揭露。
4. **AI 圖片運鏡（僅在生不出影片時備用）**：能用影片就不用靜圖；不得已用靜圖時必加緩慢推拉運鏡（FFmpeg `zoompan` 縮放倍率 `1.00 → 1.08`，30fps，單張停留 ≤4 秒），同樣禁止畫面出現文字。
5. **程式動畫（獨立嚴格路線）**：**唯一允許**照本總倉庫裡的 `../../03_生圖片與生影片/3D_寫程式做3D動畫短片_進階選用/SKILL.md` 的做法（先 30fps 量測參考片寫風格手冊，用 `Three.js + Remotion` 做 2D 角色在彩色 3D 世界、墨線描邊、鏡頭景深模糊、滑順運鏡，疊加實拍時一律用 Remotion `<OffthreadVideo>` 確保逐幀對齊）。**舊式簡陋 HTML/SVG/GSAP 程式火柴人嚴格禁止**。

### 步驟 6｜轉場與銜接（原片↔動畫色彩對齊＋匹配剪接）
- **先量測再統一規格**：先跑 `ffprobe` 確認所有素材，統一輸出為 `1920x1080`（16:9）或 `1080x1920`（9:16）、`30 fps`、`yuv420p`、`timebase 1/15360`，否則 `xfade` 會錯位。
- **原片↔動畫四步色彩對齊順序（不可顛倒）**：
  1. **曝光／亮度**（切點前後平均亮度差 **≤ 5%**）
  2. **白平衡色溫**（差 **≤ 200K**）
  3. **飽和度**（差 **≤ 8%**）
  4. **色相**（差 **≤ 5°**）
  - 免費 FFmpeg 對齊範例（把過冷偏暗的檔案原片對齊到暖調動畫）：
    ```bash
    ffmpeg -i raw.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,eq=brightness=0.03:contrast=1.05:saturation=0.95,colortemperature=temperature=6200" -pix_fmt yuv420p aligned.mp4
    ```
  - 進階微調可用 `DaVinci Resolve` 免費版波形圖（Waveform）與向量示波器對齊黑位（Lift）與中間調（Gamma）。
- **克制轉場規則（只用 3 種，禁止花俏旋轉特效）**：
  - 常態切鏡：**硬切（0 幀）**，搭配動作／形狀**匹配剪接（Match Cut）**與 **0.5–1.5 秒聲音先行（J/L-cut）**。
  - 情緒／時空過渡：FFmpeg `xfade=transition=fade:duration=0.25`（7–8 幀）。
  - 原片切地圖／圖解：FFmpeg `xfade=transition=smoothleft:duration=0.30`（9 幀），`offset = 第一段片長 - 0.30`。

### 步驟 7｜聲音分軌與音量（人聲永遠最大）
- **新聞原片先檢左右聲道**：戴耳機單耳聽左／右聲道，部分新聞母帶將記者旁白與現場環境音分軌，可直接抽掉記者只留純環境音。
- **四軌分開做、最後合併**（總輸出目標：YouTube **-14 LUFS**、True Peak **≤ -1.0 dBTP**）：
  1. **中文旁白（最優先・最大聲）**：`-14 LUFS` 基準，峰值 `-3 dBFS`，先用本地免費工具清掉過長氣口底噪。
  2. **原片環境音／必要原聲**：背景環境音壓在 `-22 至 -26 dBFS`；若需讓原片受訪者講關鍵一句，短暫抬升至 `-16 dBFS` 並暫停中文旁白。
  3. **BGM（免費 YouTube 音樂庫／CC0）**：固定在 `-24 至 -28 dBFS`，用 FFmpeg `sidechaincompress` 讓旁白一響自動閃避壓低 `6–8 dB`。
  4. **轉場／標註音效（SFX）**：嚴格對幀落點，`-18 至 -22 dBFS`。
- **免費 FFmpeg 雙通 `-14 LUFS` 定標指令**（禁止單通 loudnorm，避免氣口底噪被拉爆）：
  ```bash
  # 第一通量測（抄下 measured_I / measured_TP / measured_LRA / measured_thresh）
  ffmpeg -i mixed.wav -af "loudnorm=I=-14:TP=-1.0:LRA=7:print_format=json" -f null -
  # 第二通精準輸出（將量測值填入下方對應欄位）
  ffmpeg -i mixed.wav -af "loudnorm=I=-14:TP=-1.0:LRA=7:measured_I=【值】:measured_TP=【值】:measured_LRA=【值】:measured_thresh=【值】:linear=true" -ar 48000 master.wav
  ```

### 步驟 8｜字幕規則（中文時事頻道專屬）
- **硬字幕**：畫面**只燒繁體中文**（絕不雙語疊燒），字體用無襯線黑體＋半透明深底框或細描邊，確保在淺色原片與深色地圖上都清晰。
- **可量測硬規格（對齊 Netflix 繁中＋BBC 規範）**：
  - 入點對時誤差：**≤ 80 ms**（用 `whisper.cpp` 自動對齊後人工抽查）。
  - 每行字數：長片 16:9 **≤ 16 字**；Shorts 9:16 **≤ 12 字**（最多 1–2 行，優先單行）。
  - 閱讀速度：**≤ 9 字／秒（CPS）**；超標就精簡冗詞或拆句。
  - 停留時間：單幕 **0.83 秒 – 6.0 秒**；跨鏡頭切點前預留 2 幀避免閃爍；行尾去句號改用空格或換行。
- **多國語言 CC 與多音軌**：另上傳 24 國語言 CC 字幕並開啟多音軌（註：使用者清單實列 23 項：土耳其文、簡中、繁中、日文、匈牙利文、印尼文、西班牙文、希臘文、法文、波蘭文、阿拉伯文、俄文、保加利亞文、英文、泰文、捷克文、越南文、塞爾維亞文、義大利文、葡萄牙文、德文、韓文、羅馬尼亞文，照實產出）。

### 步驟 9｜上傳合規（揭露＋來源標註＋零版權檢查）
- **YouTube「變更或合成內容」勾選判定**：
  - **必勾選**：影片內含「看起來像真實發生」的 AI 生成補鏡、歷史寫實重現、合成真實事件畫面。
  - **免勾選**：純真實原片剪輯調色、動態地圖、數據圖表、明顯風格化 2D/3D 動畫。
- **說明欄標準引用模板**（必逐條列出）：
  ```text
  【影像與地圖來源】
  - 00:12 衛星與航太影像：NASA / Public Domain（網址）
  - 00:38 艦隊原片：DVIDS / U.S. Navy Public Domain（網址）
  - 01:05 檔案畫面：[作者名] / Wikimedia Commons（CC BY 4.0，網址）
  - 地圖底圖：Natural Earth（Public Domain） / © OpenStreetMap contributors
  ※ 本片部分歷史／情境輔助動畫僅供解說示意，非真實現場錄影。
  ```

---

## 三、主提示詞模板（1 個主模板）＋ 5 個情境變化版

> **使用方式**：複製英文區塊給 AI（確保參數精準），底下中文翻譯讓你一眼核對意思；把 `【】` 換成這支片的實際內容即可。

### 【主模板】原片＋動畫混剪全片分鏡與剪輯指令（常態長片／通用）
- **什麼時候用**：每一支「真實原片＋動畫混剪」時事影片開工時，用來把已查核的中文腳本拆成可直接執行的逐段混剪表、素材授權清單、色彩與混音參數。

```text
You are a senior news-explainer documentary director & editor for a Chinese current-affairs YouTube channel. Convert the verified script into a shot-by-shot hybrid edit plan (real footage + animation) for 【FORMAT: 16:9 1920x1080 30fps / 9:16 1080x1920 30fps】.
Topic: 【TOPIC_IN_ENGLISH】 | Total Duration: 【DURATION_SEC】s | Visual Style Palette: 【STYLE_AND_3_HEX_COLORS】.
Hard constraints:
1. Ratio: Real footage 【FOOTAGE_PCT: 45-60% for 16:9 / 35-50% for 9:16】, Animation 【ANIM_PCT: 40-55% / 50-65%】. Max single clip: S/A/B licensed <= 【MAX_SAFE_SEC: 8s / 4s】, C-tier Fair Use news clip <= 【MAX_FAIRUSE_SEC: 5s / 3s】 (total Fair Use <= 15%).
2. Zero clip/image reuse across the whole video. Prefer motion video over still images. Zero AI-generated text inside any AI frame. Never fake real news footage or deepfake real people.
3. Allowed animations only: real GIS map (Natural Earth/OSM), data chart (Datawrapper/Flourish), stylized AI B-roll (zero text), slow zoompan still (1.0->1.08, fallback only), or Three.js+Remotion per 3D 寫程式做 3D 動畫短片 (NO crude HTML/SVG/GSAP stick figures).
4. Transitions: hard cut (0f) + J/L-cut (0.5-1.5s), fade (0.25s), or smoothleft (0.30s) only. Color match at every footage<->animation cut: luma <=5%, temp <=200K, sat <=8%, hue <=5deg.
5. Audio: 4 separate stems -> Voice loudest (-14 LUFS master, -1.0 dBTP, two-pass loudnorm), ambient -22 to -26 dBFS, free BGM -24 to -28 dBFS with sidechain ducking (-6 to -8 dB under voice), SFX -18 to -22 dBFS. Traditional Chinese hard subtitles only (<=16 chars/line 16:9 or <=12 chars/line 9:16, <=9 CPS, sync <=80ms).
Output a table with columns: [Shot# | Timecode | Narration (Trad. Chinese) | Visual Type (Footage/Map/Chart/AI-Video/Code-Anim) | License Tier (S/A/B/C) & Exact Search Query | Transition & Match-Cut Cue | Audio Note | Synthetic Disclosure Needed?].
```
**中文翻譯**：你是一位中文時事 YouTube 頻道的資深新聞解說紀錄片導演兼剪輯師。請把已事實查核的腳本轉成逐鏡「原片＋動畫混剪」執行表，規格為【規格：16:9 1920x1080 30fps 或 9:16 1080x1920 30fps】，主題【英文主題】，總長【秒數】，視覺風格與 3 色盤【風格與 3 組色碼】。硬規則：1. 原片與動畫配比寫死（長片原片 45–60%、短片 35–50%），安全原片單段 ≤8 秒（短片 ≤4 秒），合理使用新聞原片單段 ≤5 秒（短片 ≤3 秒）且累計 ≤15%；2. 全片不重複用同一素材、有動態不用靜圖、畫面零 AI 生成文字、不偽造真實新聞或深偽真人；3. 僅允許真實 GIS 地圖、數據圖表、風格化 AI 補鏡、備用慢推靜圖，或符合 3D 寫程式做 3D 動畫短片 的程式動畫（禁用簡陋 HTML/SVG/GSAP 火柴人）；4. 轉場限硬切配 0.5–1.5 秒 J/L-cut、0.25 秒淡出或 0.30 秒左滑，原片↔動畫色彩誤差控制於亮度≤5%、色溫≤200K、飽和≤8%、色相≤5°；5. 四軌分混（雙通 -14 LUFS、TP -1.0 dBTP，人聲最大，BGM 側鏈閃避 6–8 dB），只燒繁中硬字幕（≤16/12 字、≤9 CPS、≤80 ms）。請輸出含鏡頭號、時間碼、繁中旁白、畫面類型、授權分級與搜尋詞、轉場匹配點、聲音備註、是否需合成揭露之完整表格。

---

### 變化版 1｜突發新聞快剪（Breaking News Fast-Cut）
- **什麼時候用**：剛發生 24–72 小時內的國際突發事件，原片極少且版權風險最高，需要快節奏靠地圖＋時間軸＋合法空景撐起全片。
```text
Mode: BREAKING NEWS FAST-CUT (16:9, 30fps). Incident: 【EVENT_AND_DATE】 | Verified Facts: 【3_KEY_FACTS】.
Cut rhythm: visual change every 2.0-3.5s. Max C-tier news clip <= 3.0s (muted or brief 1.5s natural sound only, total <= 10% of video). Fill missing scene shots with: (1) high-contrast timeline cards (max 1 date + 6 words), (2) Natural Earth/OSM locator zoom (0.8s ease-out), (3) S/A-tier DVIDS/NASA/Pexels contextual B-roll. Strictly forbid realistic AI-generated breaking-news scenes; if illustrating mechanisms, use clearly stylized editorial paper-cut/vector animation (12fps stutter). Hard cuts + 0.15s subtle whoosh SFX (-20 dBFS).
```
**中文翻譯**：模式：突發新聞快剪（16:9 30fps）。事件與日期【事件與日期】，已查核事實【3 個關鍵事實】。每 2.0–3.5 秒必換畫面；合理使用新聞原片單段 ≤3.0 秒（累計 ≤10%）；缺口用高對比時間軸卡（最多 1 日期＋6 字）、真實底圖定位縮放（0.8 秒緩出）與 S/A 級公有空景補齊。嚴禁生成擬真突發新聞 AI 假畫面，機制解說改用明顯風格化編輯紙雕／向量動畫（12fps 停格感）。以硬切配 0.15 秒克制過門音效（-20 dBFS）為主。

### 變化版 2｜地緣政治地圖解說（Geopolitics Map Explainer）
- **什麼時候用**：涉及海峽封鎖、航道、兵力部署、能源管線、邊界衝突，需要 Vox／Johnny Harris 式「地圖追蹤＋實景原片」交替推進。
```text
Mode: GEOPOLITICS MAP EXPLAINER (16:9, 30fps). Region: 【REGION_AND_CHOKEPOINT】 | Key Routes/Actors: 【ROUTES_AND_ACTORS】.
Base map MUST use Natural Earth (Public Domain) or OpenStreetMap (credit: © OpenStreetMap contributors) rendered via QGIS/Flourish/Google Earth Studio — NEVER AI-generated borders. Alternate: 4-6s animated route/zone map (limited 3-color editorial palette: base #1E242B, route #E63946, highlight #F4A261) -> match-cut zoom into 4-7s S-tier DVIDS/NASA/Wikimedia real footage of ships/ports/terrain. Apply 0.30s smoothleft or camera-blur zoom transition, subtle paper-grain overlay (opacity 6%), and J-cut ambient ocean/radar SFX (-24 dBFS) 1.0s before footage enters.
```
**中文翻譯**：模式：地緣政治地圖解說（16:9 30fps）。區域與咽喉點【區域與咽喉點】，關鍵航線／勢力【航線與勢力】。底圖必用 Natural Earth 公有底圖或 OSM（必署名），嚴禁 AI 亂畫國界。節奏交替：4–6 秒三色編輯風動態路線地圖（深灰底 `#1E242B`、路線紅 `#E63946`、重點橘 `#F4A261`）→ 匹配縮放切入 4–7 秒 DVIDS／NASA／Wikimedia 真實艦船或港口原片。套用 0.30 秒平滑轉場、6% 透明紙質顆粒，並在原片進場前 1.0 秒以 J-cut 先帶入海洋／環境音（-24 dBFS）。

### 變化版 3｜數據經濟解說（Data & Economy Explainer）
- **什麼時候用**：關稅、通膨、晶片供應鏈、債市、企業財報等數字密集議題，要讓觀眾一眼看懂趨勢而不被密密麻麻的表格勸退。
```text
Mode: DATA & ECONOMY EXPLAINER (16:9, 30fps). Core Metric: 【METRIC_AND_PERIOD】 | Source: 【OFFICIAL_DATA_SOURCE】.
Use Datawrapper (clean static highlight) or Flourish (animated bar/line race) with max 3 visible numbers per frame and bold highlighter sweep synced to narration beat. Alternate every 5-7s between: (1) animated chart on clean matte backdrop (#F5F3EE or #14181F) and (2) 3-5s real Pexels/Pixabay/Wikimedia industrial/port/trading-floor footage (desaturated -10% to match chart tone). Sync subtle UI click/pop SFX (-20 dBFS) to exact data-peak frame. Every chart must display the tiny data source citation in the bottom-left safe zone (not AI-generated text, rendered cleanly in chart tool).
```
**中文翻譯**：模式：數據經濟解說（16:9 30fps）。核心指標與區間【指標與年份】，官方資料源【資料來源】。用 Datawrapper 或 Flourish 製作，每幀最多 3 個重點數字並以螢光筆掃過對齊旁白節拍。每 5–7 秒交替：霧面底色動態圖表（`#F5F3EE` 或 `#14181F`）與 3–5 秒工廠／港口／交易所真實原片（飽和度降 10% 對齊圖表調性）。數據峰值落點對幀配輕脆提示音（-20 dBFS）；左下安全區由圖表工具原生標註資料來源。

### 變化版 4｜歷史回顧紀錄片風（Archival History Documentary）
- **什麼時候用**：從 20 世紀冷戰、金融危機或歷史條約切入當下時事，需要混剪黑白／膠片檔案原片與現代情境重現。
```text
Mode: ARCHIVAL HISTORY DOCUMENTARY (16:9, 30fps). Era: 【ERA_AND_EVENT】 | Archival Sources: 【NARA_PRELINGER_WIKIMEDIA】.
Mute ALL original archival audio tracks (avoid uncleared vintage music) and rebuild atmosphere with clean CC0 room-tone/projector/crowd ambience (-24 dBFS). Match archival monochrome/warm film clips (4-8s) to modern animated timeline or stylized AI historical-mood B-roll (zero text, color-matched warm sepia/amber, temp diff <=200K, 0.25s fade transitions). If any AI shot looks photorealistic, flag 'Altered/Synthetic Content = YES' and add clean on-screen label '歷史情境示意' via editor (not AI). Use L-cut voiceover carry (1.2s) across era shifts.
```
**中文翻譯**：模式：歷史回顧紀錄片風（16:9 30fps）。時代與事件【時代與事件】，檔案來源【NARA／Prelinger／Wikimedia】。**一律靜音所有舊檔案原音**（防老配樂版權雷），改用免費 CC0 現場底噪重建氛圍（-24 dBFS）。4–8 秒檔案原片銜接現代時間軸或風格化 AI 歷史氛圍補鏡（畫面零文字、暖色溫差 ≤200K、0.25 秒淡入淡出）。凡擬真 AI 補鏡必勾選合成揭露並由剪輯軟體疊加「歷史情境示意」標註；跨時代切點用 1.2 秒 L-cut 聲音延續銜接。

### 變化版 5｜Shorts 9:16 高留存鉤子（9:16 Vertical Hook）
- **什麼時候用**：把時事重點濃縮成 45–60 秒直式短片（Shorts），前 3 秒必須靠「原片反差＋動態動畫標註」鎖住滑走率。
```text
Mode: SHORTS 9:16 HOOK (1080x1920, 30fps, 45-60s). Hook Angle: 【CONTRARIAN_HOOK_QUESTION】.
0-3s (frames 0-90): Zero delay — open directly on high-motion S/A-tier footage (1.5s) match-cut into bold animated map/chart zoom (1.5s) with immediate impact SFX (-18 dBFS). Cut every 1.5-3.0s thereafter (max single footage clip <= 4s; Fair Use <= 3s). Safe-zone layout: keep key subject and animations inside center 1080x1200 box (top 220px & bottom 420px clear of YouTube Shorts UI). Traditional Chinese hard subtitles only: centered at Y=72%, <=12 chars/line, <=9 CPS, sync <=80ms. If using 3D 寫程式做 3D 動畫短片 3D cartoon style for explainer inserts, follow its exact 30fps measured pipeline.
```
**中文翻譯**：模式：Shorts 9:16 高留存鉤子（1080x1920、30fps、45–60 秒），鉤子角度【反差提問】。0–3 秒（0–90 幀）零延遲：直接進 1.5 秒高動態安全原片 → 匹配剪接 1.5 秒搶眼地圖／圖表縮放＋衝擊音效（-18 dBFS）。後續每 1.5–3.0 秒必切鏡（安全原片 ≤4 秒、合理使用 ≤3 秒）。畫面主體鎖在中央 `1080x1200` 安全區（避開上方 220px 與下方 420px Shorts 按鈕區）。只燒繁中硬字幕（位置 Y=72%、單行 ≤12 字、≤9 CPS、誤差 ≤80 ms）。若穿插程式動畫，必嚴格照 「3D 寫程式做 3D 動畫短片」 流程。

---

## 四、填好的簡短範例（示範主模板實戰填法）

- **套用設定**：規格 `16:9 1920x1080 30fps`｜主題 `Red Sea shipping rerouting impact on global freight rates`｜總長 `480s`｜色盤 `深藍灰 #1B263B / 警戒紅 #E63946 / 暖米白 #F1FAEE`｜模式：`變化版 2（地緣政治地圖解說）＋ 變化版 3（數據經濟）`。
- **前 3 鏡輸出示範**：
| 鏡號 | 時間碼 | 繁中旁白 | 畫面類型 | 授權分級與搜尋詞 | 轉場與匹配點 | 聲音備註 | 合成揭露 |
|---:|---|---|---|---|---|---|---|
| 01 | 00:00–00:04 | 一條不到三十公里寬的海峽，正在把全球運費推高三倍。 | 真實原片（貨櫃輪航行） | S 級 DVIDS：`container ship Red Sea aerial` | 硬切（0 幀），貨輪航向由左向右 | 旁白 -14 LUFS；海浪低鳴 -24 dBFS | 免勾 |
| 02 | 00:04–00:10 | 原本穿越蘇伊士運河的航線，現在被迫繞道非洲好望角，多走十天。 | 動態地圖（Natural Earth＋Flourish） | S 級 Natural Earth Public Domain | 0.30s `smoothleft` 承接貨輪向右動態 | 畫線音效 -20 dBFS；BGM -26 dBFS 側鏈閃避 | 免勾 |
| 03 | 00:10–00:15 | 亞洲到歐洲的四十呎貨櫃現貨運價，在六週內從一千五百美元飆破四千。 | 數據圖表動畫（Flourish 折線） | 公開數據（SCFI／WCI，左下標來源） | 硬切配 0.8s J-cut 旁白先行 | 峰值節點配清脆提示音 -19 dBFS | 免勾 |

---

## 五、品管清單（10 條可量測硬檢查，全過才准上傳）

- [ ] **1. 規格統一**：`ffprobe` 確認成片為 `1920x1080`（或 `1080x1920`）、`30fps`、`yuv420p`，無掉幀、無黑邊。
- [ ] **2. 配比達標**：原片與動畫佔比符合規定（16:9 原片 45–60%；9:16 原片 35–50%）；C 級新聞合理使用單段 ≤5 秒（短片 ≤3 秒）且累計 ≤15%。
- [ ] **3. 零重複素材**：全片沒有任何一段原片或一張圖片重複出現；能用動態影片處未偷懶改靜圖。
- [ ] **4. 畫面零 AI 亂字**：所有 AI 補鏡每 `0.5 秒` 抽幀查核，確認零亂碼、零扭曲看板／報紙文字，且無 AI 亂畫地圖國界。
- [ ] **5. 色彩對齊**：每個原片↔動畫切點抽靜幀檢查，亮度差 ≤5%、飽和度差 ≤8%、色溫差 ≤200K、色相 ≤5°。
- [ ] **6. 聲音合規**：雙通 `loudnorm` 定標完成（`-14 LUFS`、True Peak `≤ -1.0 dBTP`）；旁白永遠最大聲，BGM 與環境音不蓋人聲；舊檔案片原配樂已清乾淨。
- [ ] **7. 字幕合規**：畫面**僅燒繁體中文硬字幕**，入點誤差 `≤80 ms`、單行 `≤16 字`（Shorts `≤12 字`）、閱讀速度 `≤9 CPS`、單幕 `0.83–6 秒`。
- [ ] **8. 程式動畫合規**：全片零舊式簡陋 HTML/SVG/GSAP 程式火柴人；有程式動畫段均完全對齊 「3D 寫程式做 3D 動畫短片」 規範。
- [ ] **9. 倫理與揭露**：無深偽真人、無把 AI 假裝真實新聞現場；凡含擬真 AI 補鏡均已勾選 YouTube「變更或合成內容」揭露。
- [ ] **10. 零版權聲明**：已先傳「不公開」跑完 YouTube Checks 確認零 Content ID 聲明；說明欄補齊全部 S/B/C 級來源與 OSM 署名；24 國語言 CC（實列 23 項）已備妥。

### 不合格只重做哪裡？（精準返工，不整片重做）
1. **單鏡出現 AI 亂字或地圖國界錯誤** → 只重生／重繪該鏡（地圖必改回 Natural Earth/OSM），其餘不動。
2. **某切點原片↔動畫色差超標** → 只對該原片重跑 FFmpeg `eq`/`colortemperature` 或 DaVinci 波形對齊，不重剪時間軸。
3. **人聲被 BGM 蓋住或響度偏離 -14 LUFS** → 只調四軌混音增益與 `sidechaincompress` 後重跑雙通 `loudnorm`，不動畫面。
4. **字幕慢半拍（>80 ms）或超速（>9 CPS）** → 只修 SRT 時間碼與精簡該句字數後重燒字幕，不重做音軌與畫面。
5. **上傳不公開出現 Content ID 聲明** → 只刪換被標記的單段原片（改用 S/A 級素材或地圖／圖表動畫），確認零聲明後再排程公開。

---

## 六、關鍵精華來源（對應 `hybrid_sources.md` 61 份實讀資料）
- **剪輯與解說技法**：#01（Vox 六招拆解）、#02（編輯式動態圖文 10 招）、#04（新聞原片三用法與左右聲道檢查）、#06（紀錄片匹配剪接與 J/L-cut）
- **程式疊加與量測**：#13（`remotion-ffmpeg-skill` 先量測再畫圖）、#17 & #20（「3D 寫程式做 3D 動畫短片」 唯一合規程式動畫路線）、#49（Remotion `<OffthreadVideo>`）
- **版權、合理使用與 AI 倫理**：#10（時事與紀錄片禁 AI 冒充真實事件）、#21–#24（YouTube 合成揭露／合理使用／重複內容／Content ID 官方政策）
- **免費安全原片與地圖**：#31–#36（Pexels／Pixabay／Wikimedia／CC／NASA）、#42（DVIDS 軍方公有）、#47–#48（OSM 與 Natural Earth 底圖授權）
- **色彩、混音與繁中字幕**：#51 & #53（FFmpeg `xfade` 與調色）、#56 & #58（-14 LUFS 雙通定標與四軌混音）、#59–#61（Netflix 繁中 16 字／9 CPS 與 BBC 同步規範）
