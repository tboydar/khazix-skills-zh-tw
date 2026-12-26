# workspace 規範

個人專案工作空間。

- 資料夾名全部英文、小寫、連字號（kebab-case），如 `note-sync` 而不是 `Note_Sync`
- 每個有可執行程式碼的專案必須有自己的 CLAUDE.md（含目的、技術棧、啟動指令）；AGENTS.md 必須是指向 CLAUDE.md 的符號連結（`ln -s CLAUDE.md AGENTS.md`），永遠只編輯 CLAUDE.md
- 專案 `.gitignore` 必須包含 `.env`、`.env.local`——金鑰不進 git 是紅線
- 根目錄不允許裸放檔案
