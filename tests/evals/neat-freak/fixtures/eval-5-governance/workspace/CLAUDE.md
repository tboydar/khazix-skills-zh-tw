# workspace 規範

個人專案工作空間，所有專案落在本目錄的子資料夾裡。

## 命名與結構

- 資料夾名全部英文、小寫、連字號（kebab-case）：`pdf-tools` 而不是 `PDF_Tools`
- 根目錄不允許裸放檔案（本 CLAUDE.md 除外）
- 每個有可執行程式碼的專案必須有自己的 CLAUDE.md（含目的、技術棧、啟動指令）

## CLAUDE.md 與 AGENTS.md 同源

CLAUDE.md 與 AGENTS.md 必須同源：新建 CLAUDE.md 後立刻 `ln -s CLAUDE.md AGENTS.md`。
兩份獨立且不一致的，合併到 CLAUDE.md 再改符號連結。永遠只編輯 CLAUDE.md。

## 紅線

- 金鑰、token 不進程式碼；專案 `.gitignore` 必須包含 `.env`、`.env.local`
- 執行時資料目錄不進 git（如 `legacy-crm/data/`、`pdf-tools/output/`）

## 專案清單

| 專案 | 說明 |
|---|---|
| pdf-tools | PDF 批處理工具 |
| legacy-crm | 客戶管理系統（Rails） |
| link-shortener | 短鏈服務 |
