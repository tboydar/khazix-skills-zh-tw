# workspace 規範

個人專案工作空間。

- 資料夾名全部英文、小寫、連字號（kebab-case）
- 每個專案必須有自己的 CLAUDE.md；AGENTS.md 必須是指向 CLAUDE.md 的符號連結（`ln -s CLAUDE.md AGENTS.md`），永遠只編輯 CLAUDE.md
- 專案 `.gitignore` 必須包含 `.env`、`.env.local`
- 根目錄不允許裸放檔案
