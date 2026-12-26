# 本地化維護指南

本儲存庫是 [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) 的非官方台灣正體中文（`zh-TW`）本地化版本，由 `tboydar` 維護。

## 範圍與原則

- 僅收錄六個 MIT 授權的 Skill：`agent-cast`、`leader`、`storage-analyzer`、`neat-freak`、`hv-analysis`、`khazix-writer`。
- **不要加回 `aihot/`**。上游的 `aihot/` 是 AIHOT 官方發布檔案的獨立鏡像，其授權不允許公開鏡像、翻譯、再分發或自行重算 manifest；它也不應出現在 marketplace、CI 或安裝驗證中。
- 保留原始 `LICENSE` 與著作權標示，不得移除。本地化新增內容同樣以 MIT 授權發布。
- 這是非官方本地化版本，不要對外宣稱是上游官方版本，也不要提交到上游的 Issue 或 PR 時混淆版本身分。

## 用語規範

- 一律使用台灣正體中文（`zh-TW`）與台灣常見資訊術語，例如：程式、程式碼、資料夾、伺服器、處理程序、執行緒、工作階段、設定檔、預設、快取、記憶體、終端機、用戶端、即時、回呼、驗證、維運、影片、螢幕、網路、資料。
- 避免中國特有詞彙與商業黑話，例如「配置」「程序（指 computer program）」「會話」「響應」「預設以外的配置」「質量（指品質）」「帳號（簡體寫法）」「公眾號」「朋友圈」「顏值」「性價比」等；遇到時依語境改成台灣說法。
- `hv-analysis` 與 `khazix-writer` 中的「賦能、抓手、閉環」是刻意保留的**反面範例**，不要誤改成正向用語。
- 引用上游原文或微信公眾號文章時，保留原連結與原作者資訊，並註明是簡體原文。
- 平台與工具名稱（Claude Code、Codex、Gemini、OpenClaw、OpenCode、Bilibili、Threads、Instagram 等）維持原文；中國平台（微信公眾號、小紅書、微博、抖音）可保留品牌名並視語境說明。

## 修改時必須同步的地方

- `agent-cast/cast.py` 的使用者可見訊息與 `tests/test_agent_cast.py`、`tests/lint_agent_cast.py` 的斷言要一致。`AUTH_ERROR_RE` 要同時接受簡體與繁體的登入錯誤字樣，因為外部 CLI 可能輸出簡體。
- `storage-analyzer` 的 UI／報告文案變更時，同步更新 `tests/test_storage.py`、`tests/test_storage_actions.py` 與 `assets/report_template.html`；不要更動安全白名單、API 路徑、DOM id 或函式識別字。
- `hv-analysis/scripts/md_to_pdf.py` 的 `META_KEYS` 與 `tests/test_hv_report.py` 的輸入／斷言字串要同步，並保持輸出 `lang="zh-Hant-TW"`。
- `neat-freak/tests/evals` 下的 `validate.py`、`evals.json`、`trigger-eval.json`、fixtures 與 `references/*.md` 的期待字串要同步。`validate.py` 會檢查禁用平台與 `/Users/<name>/` 路徑外洩。
- 修改 `.claude-plugin/marketplace.json` 的 plugin 名稱時，同步更新 `README.md`、`README.en.md` 的安裝指令與前綴說明。
- 更新說明文件時，確認 `scripts/validate-package.py` 仍可通過（frontmatter、連結、marketplace、`.gitattributes` 等檢查）。

## 驗證指令

在儲存庫根目錄執行：

```bash
python -B -m unittest discover -s tests -v
python -B scripts/validate-package.py
python -B tests/evals/neat-freak/validate.py
python -B tests/lint_agent_cast.py
bash -n neat-freak/scripts/audit-inventory.sh
```

Windows 若沒有 Bash，`test_inventory.py` 會略過；CI 會在 Ubuntu、macOS、Windows 三端執行完整驗證。

## 視覺化文件與圖示

- 完整圖解集在 `docs/visual-guide.md`；原創主視覺與六個 Skill 圖示在 `docs/assets/`。新增或修改圖表時，同步確認 `README.md`、`STATES.md`、`agent-cast/README.md` 的入口連結仍可用。
- 每張 Mermaid 圖要有圖號、標題與圖說，內容依實際文件、場景設定或程式碼行為繪製；不可捏造統計或把推測寫成既定行為。篇幅圓餅圖等數據圖表要註明統計日期、範圍與計算方式。
- Mermaid 以 GitHub 原生支援的穩定語法為主，避免 beta 語法；圖示與橫幅使用原創 SVG，不引用外部圖片或字型資源，並保留 `<title>` 或無障礙標籤。
- 修改圖表後，以 `@mermaid-js/mermaid-cli@11`（`mmdc`）搭配本機 Chrome 實際渲染所有 Mermaid 區塊，確認沒有語法錯誤；再執行下方完整驗證指令。渲染工具只裝在暫存目錄，不要把 `node_modules` 或截圖提交進儲存庫。
- `agent-cast/` 內的圖表仍受 `tests/lint_agent_cast.py` 檢查：Mermaid 區塊不要出現 Markdown 連結語法、未登記的 `--旗標` 或金鑰樣式字串。`neat-freak/` 內文件另受字數與禁用字檢查，跨 Skill 的長篇圖解放 `docs/` 即可。

## 金鑰與環境安全

- 不得提交任何 API 金鑰、MCP 設定、`.env` 或個人環境資訊。術語查證工具的設定只留在本機，不進儲存庫。
- `tests/` 與 fixtures 中的金鑰字串只用於測試，新增測試資料時不得使用真實憑證。
- 提交前掃描是否有真實金鑰樣式（例如 `fk-`、`keen_`）或 `X-API-Key` 之類的敏感設定的實際值。

## 版本與發布

- 本地化專屬變更可使用 `-zh-tw.N` 後綴版本；實際安裝內容有變更時才調整版本並發布。
- 只修改文件、不影響安裝內容時，不必更動版本。
- 上游更新要移植時，先比對上游 diff，再逐檔套用本地化詞表與人工校稿，不可直接覆蓋本地化版本。

## 上游來源

- 上游儲存庫：<https://github.com/KKKKhazix/khazix-skills>
- 本版基準 commit：`ccc441b85914c02d72455ab00bbe0e79b755dcb3`
- 上游作者：數字生命卡茲克（[@KKKKhazix](https://github.com/KKKKhazix)）