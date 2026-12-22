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
