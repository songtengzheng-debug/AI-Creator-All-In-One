# 01｜找熱門題目與拆爆款影片

> 整理自 [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)、[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)、[PopostAI/popost](https://github.com/PopostAI/popost)。

## 使用說明書

- **這份在幹嘛：** 不用花錢，去各個平台看最近 30 天大家在討論什麼；再把同一類的爆紅影片找出來，拆開看它為什麼會紅。
- **誰可以用：** 任何要選題的創作者，時事／新聞、知識解說、動畫故事都適用。
- **什麼時候用：** 準備下一支影片、看到同類影片突然爆紅想知道原因、想避開已經過時的題目。
- **怎麼用：**
  1. 用 last30days 看近 30 天的熱門討論。
  2. 用 Agent-Reach 或 Popost 找出同主題的爆款影片。
  3. 先下載影片，再用每秒 30 張的方式抽畫面量測，照第三章拆解。
  4. 從拆解結果整理出至少 3 個自己的觀點，開場不要和上一支一樣。

---

## 一、找近 30 天熱點（last30days-skill）

### 1. 安裝（擇一）

- Claude Code：`/plugin marketplace add mvanhorn/last30days-skill`
- Codex、Cursor、Gemini CLI 等：`npx skills add mvanhorn/last30days-skill -g`
- Claude Desktop：下載 `.mcpb` 套件，拖進 Extensions 設定頁。
- 手動安裝：
  ```bash
  git clone https://github.com/mvanhorn/last30days-skill.git
  ln -s "$(pwd)/last30days-skill/skills/last30days" ~/.claude/skills/last30days
  ```

安裝後，Reddit、Hacker News、GitHub 預設就能用。要開更多平台（例如 YouTube、X、TikTok），先執行一次 `/last30days`，跟著設定精靈完成登入或授權。

### 2. 搜尋

```text
/last30days AI Agent
```

它會同時搜尋多個平台，依觀看、按讚、留言等互動打分數，整理成一份「近 30 天這個主題的簡報」，內容大致是：熱度排行、核心觀點彙整、若有付費來源則標出成本。

### 3. 免費與付費範圍

| 範圍 | 內容 |
| :--- | :--- |
| 預設免費 | Reddit、Hacker News、GitHub、StockTwits、公司專利、職缺頁等。 |
| 自動安裝的免費工具 | arXiv、Techmeme、Yahoo Finance（需要電腦上有對應的命令列工具，第一次執行設定精靈時會自動安裝）。 |
| 不用金鑰 | Reddit 留言、Hacker News、Polymarket、GitHub。 |
| 需要金鑰或登入 | X／Twitter 需要 `X_BEARER_TOKEN`，或登入 x.com 讀取瀏覽器紀錄。 |
| YouTube 字幕 | 需要免費軟體 `yt-dlp`。 |
| 按次計費 | LinkedIn 與 Amazon 評論需要 treg 金鑰，約每次 0.001～0.004 美元。**付費，不採用。** |
| 有免費額度 | TikTok、Instagram、Threads 需要 ScrapeCreators 金鑰，有 10,000 次免費呼叫，之後按量計費。超過免費額度的部分不採用。 |

其他說明：不用設定也能先用；研究結果留在自己電腦，除非加上 `--store` 或送到外部服務。

### 4. 怎麼判斷是不是熱點

- 看互動數：例如 Reddit 超過 1,000 個讚、X 超過 10K 個讚，可視為熱門。這是經驗門檻，不是來源的硬性規定。
- 只看最近 30 天，太舊的熱點可能已經退燒。
- 同一個話題如果在 Reddit、X、YouTube 都有高互動，優先做。

---

## 二、找同主題的爆款影片

### 1. Agent-Reach（免費讀取多個平台）

把下面這句交給 AI 助手安裝：

```text
幫我安裝 Agent Reach：https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md
```

搜尋範例：

```bash
agent-reach bilibili search "AI Agent"
```

可以得到影片標題、作者、觀看數、按讚數；字幕需要登入 B 站。

| 項目 | 說明 |
| :--- | :--- |
| 預設可用的渠道 | 共 14 個：bilibili、v2ex、github、youtube、web、xueqiu、boss、xiaoyuzhou、linkedin、reddit、twitter、facebook、instagram（部分需要登入）。 |
| 免費 | 搜尋、讀取公開內容、標題、熱門列表。 |
| B 站字幕 | 需要登入帳號（掃碼）。 |
| YouTube 語音轉文字 | 需要 Groq 或 OpenAI 金鑰，可能付費。**選用，而且要先問過本人。** |
| 需要登入 | 小紅書、boss、linkedin 等。 |
| 實驗性 | twitter、facebook、instagram 可能因平台限制而失效。 |
| 限制 | 只能讀，不能發文、留言、按讚。登入資料只留在本機，不上傳密碼。不想用任何個人帳號，可以改用雲端版 Agent Reach Cloud，但部分功能按量付費。 |

### 2. Popost（貼連結，拆出爆款結構）

```bash
npm install -g popost && popost install
```

用法範例：

```text
Reference video: https://www.tiktok.com/@somecreator/video/7698566047506517258
Use Popost to remake this viral video, following its style, structure, and hook.
My content: 把主題換成「最新手機評測」。
```

白話翻譯：參考影片是上面這個連結；用 Popost 照它的風格、結構和開頭鉤子重做；我的內容是把主題換成「最新手機評測」。

可以得到：開頭鉤子、分鏡與節奏、字幕出現的時機、色調與轉場風格。

| 項目 | 說明 |
| :--- | :--- |
| 免費 | 分析支援平台的連結（TikTok、抖音、小紅書、Instagram、X、YouTube、Threads、LinkedIn、Reddit、Bilibili、Lemon8、快手、微信、微博），看結構、風格和開頭；把連結存成靈感；瀏覽 200 多個現成模板。 |
| 可能付費 | 真正生成影片或圖片時，要用內建模型或自己的模型金鑰，費用由模型服務決定。**選用，而且要先問過本人。** |
| 配音 | 免費聲音先用；忙碌或額度不足時可能要付費。 |
| 注意 | 能不能解析要看平台是否公開。在自己電腦上剪輯和匯出不需要雲端帳號。授權是 Apache-2.0 加額外條款，對外提供服務或販售需要商業授權。 |

### 3. 平台對照

| 平台 | 免費 | 需要登入或付費 |
| :--- | :--- | :--- |
| B 站 | 搜尋、影片資訊、熱門列表 | 完整字幕需要登入 |
| YouTube | 影片資訊、搜尋、字幕文字軌 | 語音轉文字需要 Groq／OpenAI 金鑰 |
| 小紅書 | — | 登入後才能搜尋正文和留言 |
| X | 實驗性搜尋、使用者資料 | 登入後可讀完整串文 |
| Reddit | 搜尋貼文、讀正文、看留言 | 登入後可看到更多討論串 |

原則：只抓連結、標題、熱度，大多免費。要生成影片或做深度字幕比對，才可能碰到付費或登入。

---

## 三、拆解一支爆款影片

**原則：先下載影片，再用每秒 30 張抽畫面量測爆點，不憑感覺。** 來源沒寫的參數不要自己補。

### 1. 下載影片

```bash
yt-dlp -f best https://www.youtube.com/watch?v=影片代碼
yt-dlp -f best https://www.bilibili.com/video/BV1xxx
```

### 2. 每秒抽 30 張畫面

```bash
#每秒抽出 30 張畫面，存成 image_0001.png、image_0002.png……
ffmpeg -i video.mp4 -vf "fps=30" image_%04d.png
```

1. 依序看這些畫面，每張間隔約 0.033 秒。
2. 每一張都問：這一刻發生什麼？重點是什麼？觀眾的眼睛在看哪裡？
3. 標出「爆點」：觀眾注意力集中、笑點、衝擊點或情緒最高的時刻。

記錄表：

| 時間點（秒） | 畫面描述 | 爆點類型 | 備註 |
| :--- | :--- | :--- | :--- |
| 0.03 | 主角的臉出現在畫面左側 | 開頭鉤子 | 觀眾馬上鎖定主角 |
| 0.35 | 出現強調文字 | 笑點／疑問 | 製造好奇 |
| 1.20 | 主角指向右方 | 轉折 | 準備帶入下一個主題 |

### 3. 拆解項目

**A. 開頭（鉤子）**
- 目的：前幾秒抓住觀眾。
- 常見做法：畫面上直接出現大字提問；突然出現驚人數據或反轉畫面；直接問觀眾「你有沒有遇過……？」。
- 開頭大約 3～8 秒。開頭就要有清楚的人聲，背景音樂不能蓋過人聲。

**B. 結構**
- 常見順序：問題 → 解決方法 → 證據 → 結論；或開頭引起好奇 → 展示事實 → 結尾請觀眾行動。
- 以 Popost 的案例（例如李白故事）來看，可以分成：開頭鉤子、簡短背景、核心事件、高潮或轉折、結尾行動呼籲。

**C. 標題**
- 要有關鍵字，讓人一眼看出主題。常用數字、形容詞、問句。
- 常見寫法：「數據＋現象」或「爭議＋解釋」。
- 範例：「AI Agent 真的能替你寫程式嗎？實測 5 大任務」「這個行業倒下的真實原因，90% 的人都不知道」。
- 下標題前，先看同行前段班的標題，換一個角度，不要照抄。

**D. 字幕**
- 字幕出現的時間和聲音的誤差不超過 80 毫秒。
- 畫面只燒一種語言：中文頻道燒中文，英文頻道燒英文。
- 照實寫出旁白內容，關鍵句可以用粗體或顏色標出。

**E. 風格**
- 一支影片只用 1 種畫風，角色和畫風跨鏡頭要一致。
- 常見類型：AI 主持人、快節奏短鏡頭剪輯、用簡單圖形配旁白的解說動畫、真人實拍。

**紅線**
- 畫面上的字一律後製加上，不要留下 AI 生成的亂碼字。
- 不用「免費但不能商用」的音樂，也不用真實歌手的名字。
- 拆解是為了學結構，不要直接搬別人的畫面、台詞或音樂。

---

## 檢查清單

- [ ] 題目來自最近 30 天，而且有跨平台的高互動。
- [ ] 拆爆款前已下載影片，並用 `fps=30` 抽畫面量測。
- [ ] 開頭 3～8 秒有鉤子，人聲清楚。
- [ ] 標題有關鍵字，而且內容和標題相符，不是騙人點進來。
- [ ] 至少 3 個自己的觀點；開場和上一支不同。
- [ ] 字幕語言只有一種，時間誤差不超過 80 毫秒。
- [ ] 沒有重複使用同一張圖或同一段素材。
- [ ] 沒有使用付費服務，除非本人同意。
- [ ] 沒有放入個人資料。
