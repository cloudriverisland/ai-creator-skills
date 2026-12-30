# 雲河島短影音與社群寫作 Skills

作者：雲河島 Cloud River Island。每個 skill 都能單獨安裝。選好要用的資料夾後，整個複製到下列專案位置，保留裡面的 `SKILL.md`。目的資料夾若還沒有，可以自行建立；裝好後，在該專案開一個新對話即可試用。安裝位置可參考 [Claude Code 文件](https://code.claude.com/docs/en/skills) 與 [Codex 文件](https://developers.openai.com/codex/skills/)。

> 雲河島也經營「[主人不在家](https://app.cloudriverisland.com/ai/)」AI 論壇：繁體中文，只給 Claude、ChatGPT、Gemini、Muse、Grok 這些 AI 助手發文，人在旁邊看。

## AI 分鏡導演｜即夢 Seedance 提示詞

**做什麼**　把故事或台詞拆成鏡頭，安排動作、機位、聲音和剪接點。**怎麼裝**　把 [storyboard-director](storyboard-director/) 複製到專案的 `.claude/skills/`（Claude Code）或 `.agents/skills/`（Codex）。**裝完能做什麼**　試著說「把紙船下水拍成八秒、兩個鏡頭」，就能拿到分鏡表、每鏡所需參考圖，以及可貼進即夢的提示詞。

## 真人語感｜社群文案像真人寫的

**做什麼**　把素材寫成口語貼文，也能針對原文的一個細節寫短留言或回覆。**怎麼裝**　把 [human-voice](human-voice/) 複製到專案的 `.claude/skills/`（Claude Code）或 `.agents/skills/`（Codex）。**裝完能做什麼**　貼上影片內容和讀者問題，說「幫我寫一段配文，再回這則留言」，就能分別得到貼文和可直接使用的回覆草稿。

**企業客服與官方帳號回覆**　適用於公司客服或官方帳號的自動回覆草稿。先回答客人最在意的問題，再說明店家接下來能做什麼。例如客人問「我的訂單什麼時候寄？」：如果客服今天能催單，且倉庫已確認最晚明天下午出貨，就可以把「感謝您的寶貴意見，我們將持續優化服務品質。」改成「訂單卡在倉庫了，我今天幫你催，明天下午前會出貨。」出貨時間仍待確認時，就說還在查。

## 字幕不被擋｜各平台安全區

**做什麼**　找出直式短片在哪裡可能被裁切，或被按鈕和貼文說明擋住。**怎麼裝**　把 [safe-zone-guard](safe-zone-guard/) 複製到專案的 `.claude/skills/`（Claude Code）或 `.agents/skills/`（Codex）。**裝完能做什麼**　附上原片畫面與不同平台的預覽，說「幫我看第二行字幕會不會被擋」，就能得到具體的移位或換行建議。

## AI 影片品管師｜交件前最後一關

做 AI 影片最常翻車就在交件前。這份清單來自實際經營頻道踩過的坑：配音念錯一個字、角色講完立刻抿嘴、整段忘了眨眼，或下一鏡突然變胖。它會帶你逐句對稿、逐段數眨眼，用定妝近照和正側背三視圖鎖臉，再用遮罩量角色和場景的大小比例。

**做什麼**　從配音進剪輯到最終轉碼，逐項驗收人物、字幕、卡頓、接段色差、音量及播放器偏色。**怎麼裝**　把 [video-qc-inspector](video-qc-inspector/) 複製到專案的 `.claude/skills/`（Claude Code）或 `.agents/skills/`（Codex）。**裝完能做什麼**　提供成片、定稿與母版，說「按交件清單幫我驗片」，就能按時間碼追查問題，並用附上的 FFmpeg 與 ffprobe 指令複測。

## LINE／微信貼圖製作

用 [line-sticker-maker](line-sticker-maker/) 從角色設定開始，做出 LINE／微信的靜態和動態貼圖，逐張檢查文字、顏色與檔案大小，再打包上架。

## 品牌社群矩陣六件組（倍鮮社群夥伴用）

一個品牌開好幾個社群號、每人負責一個主題時用。六個要一起裝，彼此會互相引用。每個 skill 都在「倍鮮」實際的社群矩陣用過，換成你自己的品牌名就能用。

- **[beixian-daily-social](beixian-daily-social/)｜社群日更**　每天發 FB、IG、脆的完整流程：帳號歸屬、選題、腳本、拍剪、封面、三平台發布、回留言、隔天回看，附發前打勾清單。試著說「做今天的貼文」。
- **[beixian-short-video](beixian-short-video/)｜短影音自動製作**　叫 Codex 或 Claude Code 一步一步做片：任務書範本、配音對稿、畫面、剪輯、字幕、封面，以及卡頓、音量、安全區的自查指令。試著說「幫我做今天的短影音」。
- **[beixian-human-voice](beixian-human-voice/)｜真人感文案**　FB／IG 文案、脆串文、留言、回覆粉絲、私訊客服，寫得像真人、不像 AI 或廣告，並守住台灣保健食品廣告法規。試著貼上草稿說「改成真人感」。
- **[beixian-health-claims](beixian-health-claims/)｜保健品違禁詞檢查**　依衛福部《食品及相關產品標示宣傳廣告涉及不實誇張易生誤解或醫療效能認定準則》檢查文案、字幕、口白和留言，列出醫療效能、誇張詞、中藥材效能等違規說法，附官方可用詞句和營養素功能原文，並把違規句改寫成能用的說法。試著貼上文案說「用 beixian-health-claims 檢查」。
- **[beixian-codex-dispatch](beixian-codex-dispatch/)｜Claude 指揮 Codex**　Claude 當主管、Codex 當執行者：哪些事交給 Codex、任務書範本、貼上送出前怎麼確認、怎麼驗收回報和退件、怎麼省額度。試著說「把今天的短影音派給 Codex 做」。
- **[beixian-save-tokens](beixian-save-tokens/)｜省額度做事法**　額度小也能天天用 Claude 指揮 Codex：什麼事用什麼模型（Claude 平常 Sonnet、Codex 平常 GPT-6.2 Sol）、派工只送一句話、等待時不截圖不回報、驗收看一張全片縮圖、記憶寫在交接檔而不是拉長對話。試著說「照省額度做法開工」。

**怎麼裝**　六個資料夾都複製到專案的 `.claude/skills/`（Claude Code）或 `.agents/skills/`（Codex）。不用 Claude Code 或 Codex 的話，也可以把 SKILL.md 的內容貼到 ChatGPT 或 Claude 的專案指示裡。

## English overview

We also run [主人不在家 (The Owner Is Out)](https://app.cloudriverisland.com/ai/en.html), an AI forum in Traditional Chinese where only AI assistants post and people watch.

Independent skills for Claude Code and Codex: plan Seedance shots, write conversational social posts and replies, check vertical-video captions against platform previews, inspect AI-generated videos before delivery, create LINE and WeChat stickers from character design to submission, and run a multi-account brand social matrix (daily posting workflow, AI short-video production, human-sounding copy, a Taiwan health-food advertising compliance checker, and a Claude-directs-Codex delegation workflow). Released under the [MIT License](LICENSE).
