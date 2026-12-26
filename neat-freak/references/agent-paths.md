# 各平台的規則檔案、記憶和 Skill 放在哪

平台機制會變，這份速查核對於 2026-11。先看當前環境和本機規則實際是什麼樣；涉及能不能寫、大小上限這類事，以當前官方文件或本機工具的輸出為準（文末有入口）。

## 通用原則

- 區分三類檔案：人工維護的規則、Agent 自動記憶、機器產生的歷史／索引。它們不能共用同一套寫入規則。
- `MEMORY.md` 只是檔名，不代表跨平台語意相同。大小門檻必須依平台和檔案類型而定。
- 主要的規則檔案可能是 CLAUDE.md、AGENTS.md、override、匯入或符號連結；以當前工作空間宣告和實際載入鏈為準。
- 發現多個平台目錄不等於每個平台都在使用。只審當前執行平台和使用者明確納入的安裝面。

## Claude Code

| 用途 | 常見路徑 / 規則 |
|---|---|
| 使用者指令 | `~/.claude/CLAUDE.md` |
| 專案指令 | `./CLAUDE.md`、`./.claude/CLAUDE.md`、`CLAUDE.local.md`；這三個都沒有時讀 `AGENTS.md`（見下） |
| 路徑規則 | `.claude/rules/**/*.md` |
| 使用者路徑規則 | `~/.claude/rules/**/*.md` |
| 自動記憶 | `~/.claude/projects/<project>/memory/`（`autoMemoryDirectory` 設定可改位置） |
| 自動記憶索引 | 上述目錄的 `MEMORY.md` |
| Skills | `~/.claude/skills/<name>/SKILL.md` 或專案 `.claude/skills/`；外掛裡的 Skill 以 `外掛名:skill名` 出現 |

當前官方說明：

- CLAUDE.md 會完整載入，但建議控制在約 200 行以內；越長越消耗注意力並降低遵守度。這是品質預算，不是強制截斷界線。
- Claude 自動記憶 `MEMORY.md` 在工作階段啟動時只載入前 200 行或 25KB（先到者）；主題檔案依需求讀取。這個硬限制只屬於 Claude 自動記憶，不適用於 Codex 產生的記憶。
- Claude Code 從 `.claude/skills` 體系和外掛發現 Skill，官方文件不含 `~/.agents/skills`；裝在通用目錄的 Skill 要給 Claude Code 用，通常再建一個指向同一份內容的 `~/.claude/skills/<name>` 符號連結。
- Claude Code 2.1.277 起能直接讀 `AGENTS.md`，但預設只在工作目錄及其上級都沒有 `CLAUDE.md`、`.claude/CLAUDE.md`、`CLAUDE.local.md` 時才讀。所以給一個只有 AGENTS.md 的專案新建 CLAUDE.md 或 CLAUDE.local.md，會讓 Claude Code 不再讀 AGENTS.md。兩份都要生效時，在 CLAUDE.md 裡寫 `@AGENTS.md` 匯入、用符號連結，或把設定裡的 Project instructions 改成 `claude-md-and-agents-md`。更早的版本只讀取 CLAUDE.md。
- `AGENTS.override.md`、`AGENTS.local.md` 和 `.agents/` 下的檔案 Claude Code 不讀。
- 專案已經有 CLAUDE.md 或 AGENTS.md 之一，就以它為準。哪份是主要版本、另一份怎麼同源（匯入還是符號連結），按專案自己的宣告來，不擅自翻轉，也不另建內容平行的第二份。
- `@路徑` 匯入相對於寫它的那個檔案解析，最多巢狀四層。

## OpenAI Codex

| 用途 | 常見路徑 / 規則 |
|---|---|
| Codex home | `$CODEX_HOME`，預設 `~/.codex` |
| 全域性指令 | `$CODEX_HOME/AGENTS.override.md`，不存在時讀 `AGENTS.md` |
| 專案指令 | 從專案根到當前目錄逐級找 `AGENTS.override.md`、`AGENTS.md`、設定的 fallback |
| 個人 Skills | `~/.agents/skills/<name>/SKILL.md`（Agent Skills 通用目錄） |
| 專案 Skills | 從當前目錄到儲存庫根目錄逐級的 `.agents/skills/<name>/` |
| 管理員／內建 Skills | `/etc/codex/skills/`；Codex 內建的系統 Skill |
| 外掛 Skills | `$CODEX_HOME/plugins/cache/<marketplace>/<plugin>/<version>/`，以 `外掛名:skill名` 出現 |

舊版本 Codex 用過 `$CODEX_HOME/skills/`，現行文件已不列這個位置。發現它時按遺留副本處理：核對是否和 `~/.agents/skills` 裡的同名 Skill 重複，不當作現行版本。

當前官方說明：專案指令鏈合併後預設最多 32KiB，由 `project_doc_max_bytes` 控制；越靠近當前目錄的指令越晚載入。檢查 override 和 fallback，不能只找根目錄 AGENTS.md。

Codex 記憶預設關閉；開啟後存在 `$CODEX_HOME/memories_v2/`（新裝預設）或已有的 `$CODEX_HOME/memories/`。某些環境還有 rollout summaries 或 Chronicle 衍伸索引。這類檔案由 Codex 自己產生：

- 先讀當前環境給出的記憶說明；沒有明確授權時唯讀。
- 不直接改產生的 `MEMORY.md`、`memory_summary.md`、`raw_memories.md` 或 rollout summary。
- 使用者明確要求更新記憶且環境允許時，只走這個 Codex 環境規定的糾正入口，或用官方的 `/memories`、設定和 `memories.*` 設定控制記憶的產生與使用，然後等 Codex 自己重新整理。不給產生的記憶自訂大小目標、壓縮格式或專案級的檢查。

發現 `TEAM_GUIDE.md`、`.agents.md` 等檔案時，只有它們出現在 Codex fallback 設定中才把它們當指令檔案。

## 其他 Agent Skills 平台（GitHub Copilot、Qoder、Kimi Code、iFlow、CodeBuddy、Cursor、Gemini CLI 等）

Agent Skills 是開放標準（2025-12 由 Anthropic 開放），已有約 40 個產品相容本 skill 的發布格式。Claude Code 和 Codex 之外的平台不逐一維護速查表，用通用探測法：

1. **規則檔案**：GitHub Copilot 專案先檢查 `.github/copilot-instructions.md` 和 `.github/instructions/`，仍以當前宿主實際載入鏈為準。在專案根和上級目錄找 `AGENTS.md`（跨平台事實標準）、`CLAUDE.md`，以及平台專屬形態（如 `.cursor/rules/`、`.cursorrules`、平台設定裡的專案指令）。哪份實際被載入，以當前平台文件和診斷入口為準，不猜。
2. **三分法歸類**：把發現的每個知識檔案歸入三類之一——人工維護的規則、Agent 自動記憶、機器產生的歷史/索引。歸類不明時按機器產生處理（最保守）。
3. **記憶邊界**：未知平台的記憶機制找不到官方控制面時預設唯讀；不把任何其他平台的大小門檻或寫入規則套過來。
4. **降級用法**：宿主不支援 Agent Skills 時本 skill 仍可用——把 SKILL.md 全文作為規則檔案或對話指令交給 Agent，references 內容依需求跟進；執行邊界不變。

## 共存檢查

1. 列出實際存在的平台目錄（含通用目錄 `~/.agents/skills` 和專案 `.agents/skills`）和 skill realpath。
2. 核對同名 skill 是否以符號連結指向同一份內容、複製安裝，或由優先順序更高的版本覆蓋。
3. 只改權威版本；複製安裝需要明確同步機制，不能假設會自動更新。
4. 符號連結在 Windows 或受限環境可能無法使用，允許專案採用匯入或產生鏡像，只要現場規則明確且有一致性檢查關卡。
5. 驗證是否實際載入，而不是只檢查檔案存在：使用平台提供的 instruction/skill list、`/memory`、status 或等價診斷入口。

## 官方查核入口

- Agent Skills specification: <https://agentskills.io/specification>
- Agent Skills 相容產品名單: <https://agentskills.io/clients>
- Claude Code memory and CLAUDE.md: <https://code.claude.com/docs/en/memory>
- Claude Code skills: <https://code.claude.com/docs/en/skills>
- OpenAI Codex AGENTS.md: <https://learn.chatgpt.com/docs/agent-configuration/agents-md>
- OpenAI Codex skills: <https://learn.chatgpt.com/docs/build-skills>
- OpenAI Codex Memories: <https://learn.chatgpt.com/docs/customization/memories>
