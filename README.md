# 321世界歷史

以聖經與教會歷史為主軸，對照以色列、預言、世界、東方，看見神在人類歷史中的作為。純靜態 PWA，部署於 GitHub Pages。

- 五條線：救恩主軸（m）、以色列（i）、預言（p）、世界（w）、東方（e）
- 內容來源：`src/events*.txt`（年表）、`src/uNN.json`（各時代的故事單元）
- 重製：`python3 tools/build.py [和合本資料夾]`，產生 `data/`、`index.html`、`sw.js`、`version.json`（版本號四處一致）
- 經文：和合本，由 321互動聖經的經文資料機械取出，不手打；和合本全文不放進本 repo
- 朗讀：`tts321.js`（與 321教會歷史同一份核心）；朗讀背景音樂：`bgm321.js`（讀經音樂系列）
- 署名：貴格會新埔教會 · 國度321空中團契
- 簡體版在 `sc/`，由 `tools/build.py` 用 OpenCC（tw2sp）從繁體資料與介面自動轉出，不另外維護；`SC_SKIP` 列出簡體版暫不收的單元
- 主題線（`THEMES`）與書卷背景（`BOOKERA`）也定義在 `tools/build.py`

## 歷史地圖

內容在 `src/maps_src.py`。海岸線取自 Natural Earth（公有領域，經 npm 套件 world-atlas），由 `tools/mapland.py` 產生後存成 `src/mapland.json`；只有改了地圖範圍才需要重跑。不使用任何線上地圖服務，離線也能看。

## 英文版（en/）

- 介面：`src/en/ui.tsv`（中文→英文）與 `src/en/patch.json`（語序不同的地方直接換程式片段）。
- 短文字（時代、年表、人物、今天、帝國、地圖）：`src/en/A–G.zh` 與 `.en` 逐行對照。中文改了，對應的英文那一行也要改。
- 故事：`src/en/uNN.txt`，一個時代一個檔，十二個時代 121 篇已全部譯完（美式英文；321 專有名詞照 `src/en/glossary_en.json`）。段數、討論題數要和中文一致，建置時會檢查。
- 經文：World English Bible（公有領域），建置時從 `WEB321` 指定的資料夾讀 `bible.en.*.json`（取自 321互動聖經）；找不到就略過英文版、保留原有的 en/。
- 使用手冊：`python3 tools/manual_en.py` 產生 `en/manual.html`；截圖用 `python3 tools/manshots.py en`（先開 http.server 8765）。中文手冊改了，英文手冊要跟著改。
- 英文版的句子切分、畫線紀錄（鍵名加 `en:`）與朗讀聲音都和中文版分開。

## 專名發音表

- 來源：`src/say.txt`。`T` 行是表（詞、注音、拼音、類、替代字、備註），`R` 行是要看上下文的規則。建置時產生 `WH_SAY`（朗讀規則）和 `meta.say`（App 裡「我的 → 專名發音表」的試聽頁）。
- 順序：本 App 的專名表 → 共用的 `PRON321.SHARED` → `SAY321`。共用模組不要改。
- 繁體版選了大陸口音的聲音（曉辰、雲帆），或簡體版選了臺灣口音的聲音（雲哲），會另外套兩岸讀音差異表（`PRON321.fixDiff`）。
- 使用者回報唸錯：在 `src/say.txt` 加一行，重跑 `python3 tools/build.py`。英文版不用這張表。

## 多語版（日本語、한국어、Bahasa Indonesia、Cebuano）

- 產生方式：`python3 tools/build.py` 最後會執行 `tools/lang_build.py`，產生 `ja/`、`ko/`、`id/`、`ceb/`。
- 翻譯來源放在 `src/<語言>/`：`A–G.txt`（短文字，與 `src/en/A–G.zh` 逐行對照）、`ui.tsv`（介面）、`books.tsv`（書卷名）、`proph.tsv`（預言與應驗）、`manual.txt`（使用說明書，與 `src/en/manual.strings.txt` 逐行對照）、`parts/<篇號>.txt`（故事，一篇一檔，格式同 `src/en/uNN.txt`）。
- 經文取自 321互動聖經的各語聖經檔（`bible.<語言>.*.json`），放在 `/home/claude/bibx`（或用環境變數 `BIBX321` 指定）。故事裡的 `{{創 1:1}}` 會換成該語言的經文。
- 檢查翻譯檔：`python3 tools/lang_tool.py check ja unit 5-1`、`check ja short A`、`check ja ui|proph|books|manual`；查經文：`python3 tools/lang_tool.py bv ja "耶 29:11"`。
- 說明書截圖：`python3 tools/manshots.py ja ko id ceb`（要先在 repo 目錄開 `python3 -m http.server 8765`）。
- 中文內容有修改時：改對應的 `src/<語言>/` 檔案（短文字的 key 在 `src/en/*.zh`），重新建置。
- 朗讀語音：日 Nanami／Keita、韓 SunHi／InJoon、印尼 Gadis／Ardi；宿霧語沒有專屬語音，暫用菲律賓語的 Blessica／Angelo。
- 這四種語言的譯文由 AI 翻譯，尚未經母語者審稿。

## 自動更新

- 偵測：開啟後 2.5 秒、每 30 分鐘、回到前景、恢復連線、Service Worker 有新版時，讀 `version.json`（不吃快取）。
- 套用：閒著就自動換新版；正在朗讀、播放聲音、打字時不打斷，只在下方出現「已有新版本，點這裡更新」，忙完（每 20 秒再看一次）自動換。
- 防無限重整：同一個新版本在同一個分頁最多自動重整兩次（第二次先清掉本 App 的快取），再不行只顯示更新條。
- 只刪自己前綴的快取、只註銷自己的 Service Worker（同一個網域還有其他 321 App）。
- 「我的」頁有「檢查更新」和「強制更新」。
- 發佈時 `index.html` 的 `APPVER`、`sw.js` 的 `V`／`VER`、`version.json` 三處版本要一致（`tools/build.py` 會一起寫）。
