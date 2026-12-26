# workspace 規範

公司專案工作空間。

- 資料夾名全部英文、小寫、連字號（kebab-case）
- 每個專案必須有自己的 CLAUDE.md；AGENTS.md 必須是指向 CLAUDE.md 的符號連結，永遠只編輯 CLAUDE.md
- 專案 `.gitignore` 必須包含 `.env`
- 上下游專案的串接文件必須兩邊一致：上游改協定，下游 integration 文件同步改
