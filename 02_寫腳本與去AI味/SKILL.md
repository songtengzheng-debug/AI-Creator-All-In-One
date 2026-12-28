# 02｜把腳本改得像真人在講話（去 AI 味）

> 整理自 [blader/humanizer](https://github.com/blader/humanizer)。

## 使用說明書

- **這份在幹嘛：** 找出 AI 寫稿常見的 26 種毛病，把機器人腔、翻譯腔、空話改掉，讓旁白聽起來像真人在講。
- **誰可以用：** 任何寫腳本、文案、文章的創作者。
- **什麼時候用：** AI 寫好草稿之後、錄音之前。
- **怎麼用：** 先用第一節逐條檢查，再照第二節的原則改寫；也可以直接貼第三節的提示詞給 AI。
- **鐵律：** 不改變原文的意思。數字、日期、人名、引用的原話一律保留。

---

## 一、AI 寫作的 26 種毛病

### A. 繞圈子，不直接講

1. **「不是 X，而是 Y」**：例如「not just X, but Y」「less X, more Y」。前面否定的部分多半是裝飾，直接講正面的事實。
   - 原：It's not just a faster build tool. It's a workflow upgrade that saves hours every week.
   - 改：The new build tool runs faster and saves hours every week.
2. **一行式收尾與戲劇性短句**：重複總結的結尾，例如「That's the real win」「Let that sink in」「Overall」。上下文已經清楚就刪掉。
   - 原：We cut cold starts in half. No hacks. No workarounds. That's the real win.
   - 改：We cut cold starts in half without adding workarounds.
3. **聽起來很深的空話**：例如「at its core」「the currency of」「the architecture of」。比喻真的能講清楚才留，否則直接講事實。
   - 原：Trust is the currency of remote work. At its core, it's about keeping commitments across time zones.
   - 改：Remote teams depend on people keeping commitments across time zones.
4. **先鋪陳再講重點**：例如「Here's the thing」「Honestly?」「Let's dive in」「I'm thrilled to announce」。直接講重點。
   - 原：Here's what you need to know. Sharing a build folder saves space.
   - 改：Sharing a build folder saves space, but one checkout can run another checkout's code.
5. **跟不存在的人爭辯**：例如「I'm not saying」「don't get me wrong」「some might say」。直接講決定或事實。
   - 原：I'm not saying we should skip testing, but we need to ship the fix today.
   - 改：We need to ship the fix today.

### B. 句式太規律

6. **硬湊三連**：為了湊三項而列舉，例如「connection, collaboration, and peer feedback」。真的有三個不同重點才留。
   - 原：The workshop offers connection, collaboration, and peer feedback on drafts.
   - 改：Bring a draft to the workshop. You'll swap with a partner and give each other feedback.
7. **每句開頭都一樣**：例如連續「We checked…」。合併句子，或換一種開頭。
   - 原：We checked the logs. We checked the config. We restarted the worker.
   - 改：We checked the logs and config, then restarted the worker.
8. **破折號當萬用連接**：大量用「—」串句子。改用逗號或重新排句子。
   - 原：The rollout — delayed twice already — starts Monday — assuming QA signs off.
   - 改：The rollout, already delayed twice, starts Monday if QA signs off.
9. **限定詞疊加**：例如「could potentially」「might arguably」。只留一個，或不需要就不寫。
   - 原：It could potentially be argued that the survey might suggest returns are rising.
   - 改：The survey suggests returns may be rising.
10. **到處加連字號**：例如「well-documented」。看文風決定；技術名詞的連字號保留。
    - 原：The process is well-documented.
    - 改：The process is well documented.
11. **被動句與沒有主詞**：講清楚是誰做的，除非刻意強調結果或不知道是誰做的。
    - 原：Your application was rejected by the board. A new application may be submitted in May.
    - 改：The board turned down your application. You can apply again in May.

### C. 誇大與借權威

12. **AI 愛用的字**：additionally、crucial、delve、intricate、landscape、meaningful、pivotal、robust、showcase、tapestry、underscore 等。換成具體細節。
    - 原：Additionally, the widespread adoption of pasta is an enduring testament to Italian influence on the Somali culinary landscape.
    - 改：Pasta dishes such as baasto became common in Somalia under Italian colonial rule.
13. **把小事講成大事**：把普通的改變說成里程碑或改變一切。刪掉誇張，留下事實。
    - 原：Exporting a 2 GB file used to take 14 minutes. Now it takes 11. That's the kind of improvement that changes how teams think about work.
    - 改：Exporting a 2 GB file now takes 11 minutes, down from 14.
14. **關係講得很模糊**：例如「associated with」「connected to」卻不說是什麼關係。講清楚。
    - 原：He was associated with Acme Corp, which he co-founded in 2021.
    - 改：He co-founded Acme Corp in 2021.
15. **句尾掛空洞的 -ing 補充**：例如 highlighting、underscoring、reflecting、symbolizing、showcasing 後面接著空泛解讀。只留事實。
    - 原：Revenue grew 18% in Q3, underscoring strong execution and reflecting growing demand.
    - 改：Revenue grew 18% in Q3.
16. **廣告腔**：例如「nestled in the heart of」「breathtaking」「groundbreaking」「must-visit」。換成看得到、感受得到的事實。
    - 原：Nestled in the heart of downtown, our boutique hotel offers breathtaking skyline views and an unmatched guest experience.
    - 改：The hotel is downtown and has skyline views.
17. **借權威**：例如「Industry experts say」「according to…」，卻沒有實際論點。刪掉空話，留下真正的證據。
    - 原：Industry experts say long forms hurt conversion. In our test, 7 of 10 users dropped off at step three.
    - 改：In our test, 7 of 10 users dropped off at step three of the form.
18. **不用簡單的 is、are、has**：改用「serves as」「stands as」「boasts」「features」。能用簡單動詞就用。
    - 原：The CLI serves as the main interface and features built-in retries.
    - 改：The CLI is the main interface and has built-in retries.

### D. 格式裝飾

19. **粗體當裝飾**：每個名詞都加粗。只保留真正要強調的定義或警告。
    - 原：- **Search:** Search now checks invoice numbers.
    - 改：You can now search by invoice number. Exports include refunds too.
20. **裝飾性標題**：標題加表情符號或寫得很華麗。改成直接說明這一段在講什麼。
    - 原：## 🚀 All Six Options, On One Screen
    - 改：## How the six options compare
21. **彎引號**：檢查 “ ” 這類彎引號是否符合目標格式；直接引用時保留原本的符號。這一項只當輔助檢查。

### E. 聊天和草稿留下的痕跡

22. **聊天機器人的客套話**：例如「Great question!」「You're absolutely right」「I hope this helps」「Want me to go deeper?」。刪掉。
    - 原：Great question! Here's a summary. They moved the deadline to Thursday. Let me know if you'd like a deeper dive.
    - 改：They moved the deadline to Thursday.
23. **知識限制的免責聲明與猜測**：例如說資料截止到某天，或猜測某人的動機。改成客觀說明資料沒寫什麼，或直接刪掉。
    - 原：Information about her early life is not publicly available, suggesting she prefers to maintain a low profile.
    - 改：The sources say nothing about her early life.
24. **第一句重複標題**：標題下面第一句又講一次標題。第一句改成提供新資訊。
    - 原：## Uptime ／ Uptime is critical. We promise 99.9% uptime per 30-day month.
    - 改：## Uptime ／ We promise 99.9% uptime per 30-day month (about 43 minutes of downtime).
25. **講文件本身，而不是講主題**：例如「the table below compares」「compiled from」。直接講內容。
    - 原：The figures in the table below are drawn from vendors' published prices. A blank indicates an unpublished price.
    - 改：We checked vendors' published prices in June. A blank means the vendor didn't publish a price.

### F. 寫錯對象

26. **重複講讀者已經知道的事**：直接講答案，保留證據和下一步。
    - 原：As you know, we agreed that we need 99% of requests under 400 ms. The results are in. Across 41,228 requests, 99.4% finished under 400 ms. So yes, we can ship today.
    - 改：Yes, we can ship today. Across 41,228 requests, 99.4% finished under 400 ms, beating our 99% target.

---

## 二、改寫原則

1. **精簡：** 刪掉多餘的形容詞、空洞的稱讚和不必要的連接詞。每個字都要有用。
2. **保留事實：** 不改數字、日期、專有名詞和引用的原話。
3. **語氣一致：** 同一篇從頭到尾語氣一致。開頭是口語，中間就不要突然變成公文。
4. **配合觀眾：** 中文稿用白話，避開書面腔和翻譯腔；英文稿用自然口語，避開正式說教腔。
5. **開頭與結尾：** 開頭不要用「在這個數位時代……」「我們很高興告訴大家……」，直接講重點或提問。結尾不要用「總而言之可以看出……」硬做總結，改成自然收尾或請觀眾做一件事。

---

## 三、可直接套用的提示詞

### 1. 直接改寫

```markdown
Humanize this:
[貼上需要改寫的文字]

Rules:
- Eliminate AI-sounding patterns: forced triads, "Not X but Y" structures, overused AI words (delve, landscape, pivotal), and passive voice where the actor is clear.
- Make it conversational and direct. Use short sentences. Avoid decorative formatting (bold everywhere, emojis in headings).
- Preserve all numbers, dates, names, and direct quotations exactly.
- Write in a natural human tone suitable for a [主題，例如 tech review / storytime / business news] script.
```

白話翻譯：把下面的文字改得像真人寫的。去掉硬湊三連、「不是 X 而是 Y」、AI 愛用的字，以及能講清楚是誰做的被動句。用口語、直接、短句，不要到處加粗或在標題加表情符號。數字、日期、名字、原話一字不改。語氣要適合指定主題的腳本。

### 2. 照自己的語氣改寫（要附寫作樣本）

```markdown
Humanize this in my voice.

Writing sample:
[貼上 2～3 段你自己寫的、和草稿同類的文字]

Draft:
[貼上需要改寫的文字]

Rules:
- Use the writing sample for style only (rhythm, vocabulary, capitalization, punctuation).
- Take the facts from the draft.
- Eliminate the 26 AI patterns listed in the Humanizer guide (staging, inflated significance, etc.).
- Output only the rewritten text. Do not explain the changes.
```

白話翻譯：用我的語氣改寫。樣本只用來學語氣、用字和標點；事實以草稿為準。去掉 26 種 AI 寫法。只輸出改好的文字，不要解釋。

### 3. 只檢查、不改寫

```markdown
Review this for AI writing patterns. Don't rewrite it.
Highlight any of the 26 patterns found (staging, triads, overused words, passive voice, etc.) and explain why they feel machine-generated. Focus on: sentence rhythm, word choice, and unnecessary hedging.
```

白話翻譯：檢查這段文字有哪些 AI 寫法，不要改寫。標出找到的毛病，說明為什麼像機器寫的，重點看句子節奏、用字和不必要的保留語氣。

---

## 四、用在影片旁白腳本

### 1. 結構

- **砍掉開場廢話：** 不要「今天我們要來談談……」。直接講事實。例如改成「這集結局的轉折，主角為了救朋友……」。
- **合併重複敘述：** 「我們查了數據。我們查了設定。」改成「我們查了數據和設定，然後……」。
- **拿掉誇大標語：** 「這絕對是史上最……」改成具體事實，例如「這集的結局轉折很驚人」。
- **被動改主動：** 「本作被譽為……」改成「很多人說這部作品……」。
- **不要重講觀眾已知的背景：** 「正如大家所知……」可以直接進入主題，只在必要時補一句關鍵背景。

### 2. 用字

- 刪掉 underscore、highlighting、nestled、breathtaking 這類字，改講看得到的事實。
- 句子長短交錯，可以混用陳述句、問句和短句，不要每句都用同一個主詞開頭，也不要一直用破折號。
- 數字直接講，不要在後面加空泛解讀。

### 3. 不同類型頻道的重點

| 頻道類型 | 重點 | 提示詞可以加強的地方 |
| :--- | :--- | :--- |
| 時事／新聞 | 去掉「值得關注的是」「綜合來看」這類新聞腔。 | 直接點出人物和事實，用「其實」「話說」這類口語連接。 |
| 動畫／故事、電影解說 | 保留戲劇衝突和情感，但不要替觀眾預告情緒，例如「令人驚嘆的是」。 | 直接寫角色做了什麼。例如「主角皺眉，盯著地圖看了很久」。 |
| 商業財經 | 數字多、容易借權威。數字一定保留，語氣要去掉。 | 以事實為主。例如「據統計，本季營收占比提升 5%」。 |
| 英文品牌案例 | 去掉被動句和企業公文腔。 | 用 and、but、so 連接，句子縮短。 |
| 助眠長片 | 原文若是經典文字，不要改原意，只調整旁白語氣讓它平順。 | 數字、地名要和原文一致，不要出現 synergy 這類商業用語。 |
| 科普 | 簡單講清楚，不要誇大研究結果。 | 用日常比喻解釋，但數據和來源不變。例如「這項研究在量子力學上有新發現」。 |

---

## 檢查清單

- [ ] 開頭、中段、結尾語氣一致；沒有把正常的句子誤刪。
- [ ] 數字、百分比、名字和資料來源完全一致。
- [ ] 沒有連續句子用同一個開頭，沒有一長串破折號，沒有硬湊的列舉。
- [ ] 已搜尋並處理 underscore、nestled、breathtaking、pivotal 等字。
- [ ] 開頭直接進入主題，結尾自然收尾。
- [ ] 沒有聊天機器人的客套話或免責聲明。
