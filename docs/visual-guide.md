<div align="center">
<img src="./assets/khazix-hero.svg" alt="Khazix Skills 台灣正體中文版：六個 MIT 授權的 Agent Skill" width="100%">
</div>

# 🗺 Khazix Skills 視覺化圖解

> 用圖解、圖示、圖說與圖表，快速看懂六個 Skill 怎麼選、怎麼用、怎麼運作。
> 本指南依儲存庫內的文件、場景設定與程式碼行為整理；回到 [README](../README.md) · [English README](../README.en.md)。

這裡共有 **20 張 Mermaid 圖解與圖表**（流程圖、序列圖、狀態圖、心智圖與實際數據圓餅圖），加上六張原創 SVG Skill 圖示與一張主視覺橫幅。Mermaid 由 GitHub 原生渲染；若在終端機或編輯器閱讀，請使用支援 Mermaid 的檢視器。

---

## 🎨 六個 Skill 的圖示

<table>
<tr>
<td align="center" width="33%"><img src="./assets/icons/agent-cast.svg" width="72" height="72" alt="agent-cast 圖示"><br><b>agent-cast</b><br><sub>多模型協作</sub></td>
<td align="center" width="33%"><img src="./assets/icons/leader.svg" width="72" height="72" alt="leader 圖示"><br><b>leader</b><br><sub>目標設定</sub></td>
<td align="center" width="33%"><img src="./assets/icons/storage-analyzer.svg" width="72" height="72" alt="storage-analyzer 圖示"><br><b>storage-analyzer</b><br><sub>清理磁碟</sub></td>
</tr>
<tr>
<td align="center" width="33%"><img src="./assets/icons/neat-freak.svg" width="72" height="72" alt="neat-freak 圖示"><br><b>neat-freak</b><br><sub>知識收尾</sub></td>
<td align="center" width="33%"><img src="./assets/icons/hv-analysis.svg" width="72" height="72" alt="hv-analysis 圖示"><br><b>hv-analysis</b><br><sub>橫縱研究</sub></td>
<td align="center" width="33%"><img src="./assets/icons/khazix-writer.svg" width="72" height="72" alt="khazix-writer 圖示"><br><b>khazix-writer</b><br><sub>長文寫作</sub></td>
</tr>
</table>

## 📖 閱讀圖例

| 圖示／符號 | 代表 | 說明 |
|---|---|---|
| 👤 | 使用者 | 提出需求、確認或授權的人 |
| 🤖 | 主助手／Agent | 正在與你對話、負責核對與定案的 AI 助手 |
| 🎭 🧭 💽 🧹 🔭 ✍️ | 六個 Skill | 分別為 agent-cast、leader、storage-analyzer、neat-freak、hv-analysis、khazix-writer |
| 🟢 🟡 🔴 🔵 | 磁碟清理分級 | 可自動清理／需人工判斷／謹慎清理／系統及其他 |
| 實線箭頭 `-->` | 主要流程 | 資料、任務或操作的主要流向 |
| 虛線箭頭 `-.->` | 提示、回饋或核對 | 輔助說明、回饋路徑或需要留意的事項 |
| 菱形 | 判斷 | 依條件分流的決策點 |
| `done` | 已完成路徑 | `storage-analyzer` 伺服器實際完成處理的路徑清單 |

圖號只用來索引，不代表必須照順序使用；同一個任務可以串接多個 Skill。

## 🗂 圖解目錄

- [🧭 全域導覽](#overview) — 圖 1–3：資料流、安裝路線、本地化維護
- [🎭 agent-cast](#agent-cast) — 圖 4–6：場景選型、交辦工作、唯讀核對
- [🧭 leader](#leader) — 圖 7–8：任務書流程、目標與護欄
- [💽 storage-analyzer](#storage-analyzer) — 圖 9–11：掃描流程、三色權限、清理請求
- [🧹 neat-freak](#neat-freak) — 圖 12–14：五步收尾、知識分流、刪除授權
- [🔭 hv-analysis](#hv-analysis) — 圖 15–16：雙軸研究、報告交付
- [✍️ khazix-writer](#khazix-writer) — 圖 17–19：寫作流程、四層自檢、文章原型
- [📊 資料圖表](#data) — 圖 20：文件篇幅分布
- [🔗 延伸圖解](#more) — STATES.md 與 agent-cast README 的圖解

---

<a id="overview"></a>
## 🧭 全域導覽

### 圖 1｜從需求到產出的資料流

```mermaid
flowchart LR
  subgraph Inputs ["📥 常見輸入"]
    I1["🗣️ 一句<br/>模糊想法"]
    I2["📄 素材、連結<br/>或草稿"]
    I3["🧑‍💻 專案改動<br/>或文件"]
    I4["💽 磁碟空間<br/>不足"]
  end
  subgraph Skills ["🧰 Khazix<br/>Skills · zh-TW"]
    S1["🧭 leader"]
    S2["🎭 agent-cast"]
    S3["💽 storage-<br/>analyzer"]
    S4["🧹 neat-freak"]
    S5["🔭 hv-analysis"]
    S6["✍️ khazix-<br/>writer"]
  end
  subgraph Outputs ["📤 常見產出"]
    O1["可貼上的任務書"]
    O2["核對後的<br/>第二意見與判斷"]
    O3["互動式磁碟報告<br/>與清理建議"]
    O4["同步後的文件、<br/>規則與記憶"]
    O5["PDF／HTML<br/>研究報告"]
    O6["通過四層自檢<br/>的長文"]
  end
  I1 --> S1 --> O1
  I3 -->|"需要第二意見或審查"| S2 --> O2
  I4 --> S3 --> O3
  I3 --> S4 --> O4
  I2 --> S5 --> O5
  I2 --> S6 --> O6
  classDef input fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef skill fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef output fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  class I1,I2,I3,I4 input;
  class S1,S2,S3,S4,S5,S6 skill;
  class O1,O2,O3,O4,O5,O6 output;
  style Inputs fill:#F8FAFC,stroke:#94A3B8,color:#334155
  style Skills fill:#FAF5FF,stroke:#C4B5FD,color:#4C1D95
  style Outputs fill:#F0FDF4,stroke:#86EFAC,color:#166534
```

**圖說**：六個 Skill 各自對應不同的起點與產出，從左上方的「一句模糊想法」到左下方的「磁碟空間不足」，都能找到合適的入口。虛線與實線都是概念上的對應，不是固定管線。

**讀圖**：實務上經常串接使用。例如先用 `leader` 寫出任務書，再交給 `agent-cast` 的 `work` 場景請另一個模型執行，驗收後用 `neat-freak` 同步文件；`hv-analysis` 查到的素材也能成為 `khazix-writer` 的寫作材料。

---

### 圖 2｜安裝路線圖：手動、外掛與目錄

```mermaid
flowchart TB
  R["📦 GitHub 倉庫<br/>tboydar/<br/>khazix-skills-<br/>zh-tw"]
  Q{"想怎麼安裝？"}
  R --> Q
  Q -->|"只裝一個 Skill"| M["📁 手動放入<br/>整個 Skill<br/>資料夾"]
  Q -->|"六個一起裝、方便更新"| P["🧩 外掛市集<br/>安裝"]
  M --> M1["🌐 所有專案：<br/>~/.claude/skills<br/>或<br/>~/.agents/skills"]
  M --> M2["📂 單一專案：<br/>.claude/skills<br/>或<br/>.agents/skills"]
  P --> P1["Claude Code<br/>外掛名稱帶<br/>khazix-skills-<br/>zh-tw: 前綴"]
  P --> P2["Codex<br/>codex plugin<br/>指令"]
  M1 --> L["🤖 Agent 載入<br/>SKILL.md<br/>與配套檔"]
  M2 --> L
  P1 --> L
  P2 --> L
  L --> U["💬 用自然語言<br/>觸發，或輸入<br/>/指令"]
  W["⚠️ 外掛與手動<br/>請擇一，避免<br/>出現兩份相同<br/>Skill"] -.-> P
  W -.-> M
  classDef source fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef action fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef result fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  classDef warn fill:#FEF3C7,stroke:#D97706,color:#78350F;
  class R source;
  class M,M1,M2,P,P1,P2 action;
  class L,U result;
  class W warn;
```

**圖說**：上方是從 GitHub 取得完整專案；中間分成「手動安裝」與「外掛安裝」兩條路線；下方是 Agent 載入 Skill 後的使用方式。

**讀圖**：手動安裝務必放進**整個資料夾**，不能只複製 `SKILL.md`，否則會缺腳本與參考資料。Claude Code 的全域目錄是 `~/.claude/skills/<skill-name>/`，Codex、Gemini CLI、GitHub Copilot 等常見目錄是 `~/.agents/skills/<skill-name>/`；專案內則用 `.claude/skills/` 或 `.agents/skills/`。外掛與手動安裝擇一即可，詳細指令見 [README 的安裝方式](../README.md#-安裝方式)。

---

### 圖 3｜本地化維護與發布流程

```mermaid
flowchart TD
  U["⬆️ 上游<br/>khazix-skills<br/>比對 commit<br/>差異"] --> D{"是否為 aihot？"}
  D -->|"是"| X["⛔ 排除<br/>不翻譯、<br/>不再分發"]
  D -->|"否"| T["🈶 轉成台灣<br/>正體中文<br/>OpenCC 初轉<br/>與術語表"]
  T --> C["✍️ 人工校稿<br/>台灣用語、<br/>引語、LICENSE"]
  C --> V["🧪 本機驗證<br/>unittest、<br/>validate-<br/>package、<br/>eval、lint"]
  V --> CI["☁️ GitHub<br/>Actions<br/>Ubuntu × macOS<br/>× Windows"]
  CI -->|"全部通過"| P["🚀 推送 main；<br/>必要時建立<br/>Release"]
  CI -->|"失敗"| F["🔧 修正後重跑"]
  F --> V
  classDef ok fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  classDef stop fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  classDef work fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef check fill:#FEF3C7,stroke:#D97706,color:#78350F;
  class X stop;
  class T,C,V work;
  class D,CI check;
  class P ok;
  class F stop;
```

**圖說**：維護本地化版本時，先確認上游變更的授權範圍，再進行轉換與人工校稿，最後經過本機與三平台 CI 驗證才推送。

**讀圖**：`aihot/` 的授權不允許公開鏡像、翻譯或再分發，因此遇到時直接排除；CI 在 Ubuntu、macOS、Windows 三端執行完整驗證。日常只修改文件或圖形資產、不動安裝內容時，不需要調整版本號。

---

<a id="agent-cast"></a>
## 🎭 agent-cast：多模型協作

<img src="./assets/icons/agent-cast.svg" width="64" height="64" alt="agent-cast 圖示">

讓你正在使用的 AI 助手，呼叫電腦上其他已安裝並登入的 AI 命令列工具一起合作。你只要照平常說話，主助手會處理要找誰、怎麼交辦，以及結果回來後怎麼核對。詳細說明見 [agent-cast/README.md](../agent-cast/README.md)。

### 圖 4｜五種場景怎麼選

```mermaid
flowchart TD
  Q{"想請其他模型<br/>做什麼？"}
  Q -->|"還沒想到做法，<br/>想多看不同走法"| P["📋 plan<br/>提方案<br/>各自獨立<br/>提出方案，<br/>不偷看目前方案"]
  Q -->|"方案已寫好，<br/>想先找漏洞"| C["🔍 check<br/>看方案<br/>唯讀、最多<br/>兩輪，回報<br/>事實出入與風險"]
  Q -->|"有一件可獨立交辦、<br/>也能驗收的工作"| W["🛠 work<br/>交辦工作<br/>在乾淨的<br/>獨立副本寫入，<br/>驗收後再合併"]
  Q -->|"剛改完，<br/>想先審再交出去"| R["🧪 review<br/>審改動<br/>帶入未提交<br/>改動與新檔，<br/>只看不改"]
  Q -->|"卡關、報錯<br/>或想聽不同意見"| A["💬 ask<br/>隨便問<br/>開放式問答，<br/>不預設執行任務"]
  P --> N["🤖 主助手回到<br/>程式碼核對，<br/>再整合或定案"]
  C --> N
  W --> N
  R --> N
  A --> N
  N --> O["✅ 採納、<br/>修正、合併<br/>或補件"]
  classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef scene fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef host fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef done fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  class Q decision;
  class P,C,W,R,A scene;
  class N host;
  class O done;
```

**圖說**：五個內建場景的差異在於「能否寫入」、「是否自動帶入改動」、「最多幾輪」與「用什麼角度回答」。所有回覆都只是線索，最後由主助手核對程式碼後定案。

| 場景 | 何時使用 | 寫入 | 重要設定 |
|---|---|---|---|
| `plan` 提方案 | 方向未定、做法不只一種 | 只看不改 | 思考深度 `high`；不把目前方案給對方看 |
| `check` 看方案 | 方案寫好、動手前 | 只看不改 | `max_rounds: 2`；只列事實出入與風險，不替對方決定 |
| `work` 交辦工作 | 邊界清楚、一頁能說明白、可獨立驗證 | 可寫入 | 只在主助手準備的乾淨獨立目錄；主助手驗收、提交與合併 |
| `review` 審改動 | 改完、交出去前 | 只看不改 | `exec: false`、`max_rounds: 2`、`diff: true` |
| `ask` 隨便問 | 報錯、取捨或看不懂的程式碼 | 只看不改 | 無預設思考深度與輪數限制；不套用其他場景時使用 |

---

### 圖 5｜交辦工作（work）的獨立副本流程

```mermaid
flowchart TD
  U["👤 使用者：<br/>這部分交給<br/>Codex 做"] --> M["🤖 主助手"]
  M --> C{"目標目錄有<br/>未提交改動？"}
  C -->|"有"| B["⛔ 先攔下<br/>要求先給<br/>乾淨的獨立目錄"]
  C -->|"沒有"| T["📝 送出任務：<br/>目標和為什麼、<br/>不要動的、<br/>已排除做法、<br/>完成條件"]
  B --> G["📁 主助手準備<br/>乾淨副本<br/>（例如 git<br/>worktree）"]
  G --> M
  T --> W["🛠 其他模型<br/>在獨立目錄<br/>執行與驗證"]
  W --> R["📨 回傳結果、<br/>改動、驗證<br/>與沒把握的事"]
  R --> V["🔎 主助手檢查<br/>改動並重新<br/>執行驗證"]
  V --> Q{"驗收通過？"}
  Q -->|"是"| J["✅ 由主助手<br/>合併並提交"]
  Q -->|"否"| F["↩️ 退回修正<br/>或重新交辦"]
  classDef user fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef host fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef guard fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef stop fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  classDef ok fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  class U user;
  class M,T,V host;
  class C,Q guard;
  class B,F stop;
  class G,W,R,J ok;
```

**圖說**：`work` 的重點是「隔離執行、回來驗收」。主助手負責準備乾淨副本、檢查改動、重跑驗證、合併與提交；被派出的模型只在那份獨立副本裡工作。

**讀圖**：`cast.py` 在寫入場景啟動前會檢查目標目錄；若目錄有未提交改動會直接攔下，除非明確覆寫。這也是為什麼應由主助手先準備 `git worktree` 或乾淨副本，而不是把目前工作區直接交出去。詳細設定見 [agent-cast/README.md](../agent-cast/README.md) 與 [scenes/work.md](../agent-cast/scenes/work.md)。

---

### 圖 6｜唯讀請求和事前、事後核對的序列

```mermaid
sequenceDiagram
  autonumber
  actor U as 👤 使用者
  participant M as 🤖 主助手
  participant C as 🎭 agent-cast
  participant S as 🧠 其他模型 CLI 或 ACP
  participant D as 📁 目標目錄
  U->>M: 幫我請 Gemini 看看這個方案
  M->>C: 啟動 check 場景，指定目錄與任務
  C->>D: 呼叫前拍下目錄與 HEAD 快照
  C->>S: 提示詞要求只看不改、不提交、不再轉派
  S->>D: 唯讀查看程式碼與目錄
  S-->>C: 回傳事實出入、風險與建議
  C->>D: 呼叫後再次比對快照
  alt 檔案或 HEAD 有變動
    C-->>M: 標示防護觸發，提醒先檢查改動
  else 沒有變動
    C-->>M: 回傳回答與工作階段 ID
  end
  M->>D: 逐條回到原始碼核對
  M-->>U: 說明哪些已核對、哪些是推測或未查
  Note over C,S: 約束靠提示詞加上前後快照，不是系統層硬隔離；勿用於來歷不明的程式碼。
```

**圖說**：這張序列圖對應 `check`、`review`、`ask`、`plan` 等唯讀場景。主助手不是把對方的回答照單全收，而是回到程式碼逐條核對，再決定採納哪些內容。

**讀圖**：注意兩個容易誤解的地方：第一，唯讀約束是「提示詞＋事後目錄快照比對」，不是系統層強制隔離，所以不要拿來審查來歷不明的外部程式碼或陌生儲存庫；第二，主助手與你之間的往來是摘要，細節仍以原始碼與實際執行的驗證為準。另見 [agent-cast/README.md](../agent-cast/README.md) 的「機制與限制」。

---

<a id="leader"></a>
## 🧭 leader：目標設定

<img src="./assets/icons/leader.svg" width="64" height="64" alt="leader 圖示">

把一句模糊想法拆成 AI 能獨立跑完、也能驗收的任務書。它只做「定義目標」這件事，支援 `/goal`；**寫任務書本身不授權開工、呼叫其他 Agent 或提高權限**。見 [leader/SKILL.md](../leader/SKILL.md)。

### 圖 7｜從一句想法到可驗收的任務書

```mermaid
flowchart TD
  A["💡 一句<br/>模糊想法"] --> B["🔎 先自己查<br/>入口、失敗現象<br/>驗收腳本、<br/>專案規則、CI"]
  B --> B1["🧪 能安全實測<br/>就實測<br/>未執行的指令<br/>標為待驗證"]
  B1 --> C{"還缺影響目標、<br/>範圍、授權或<br/>驗收的決定？"}
  C -->|"是"| D["🙋 集中提問，<br/>每題附建議<br/>沉默不等於同意"]
  C -->|"否"| E["✍️ 撰寫任務書"]
  D --> E
  E --> F["📋 任務書<br/>四要素<br/>目標、關鍵約束<br/>完成條件、證據"]
  F --> G["📨 貼到 /goal<br/>或一般任務交辦"]
  G --> H["🤖 執行者：<br/>可逆細節<br/>自行判斷"]
  H --> I["🧪 主助手或<br/>使用者依證據<br/>驗收"]
  N["⚠️ 寫任務書<br/>不授權開工、<br/>調用其他<br/>Agent 或<br/>提高權限"] -.-> F
  classDef step fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef decide fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef doc fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef warn fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  class A,B,B1,D,H,I step;
  class C,G decide;
  class E,F doc;
  class N warn;
```

**圖說**：`leader` 先把能查的事實查清楚，真的缺少影響目標、範圍、授權或驗收的決定時才集中詢問；接著把確認過的邊界寫成任務書，交給執行者完成並依證據驗收。

**讀圖**：任務書的核心是四個要素：**目標**（完成後誰能做什麼）、**關鍵約束**（不能變的邊界與哪些動作另需授權）、**完成條件**（用什麼證據判斷做到）、**證據**（重現方式、測試或可查的紀錄）。只把已確認的邊界寫成硬要求；可逆細節留給執行者判斷。涉及保密、新費用或跨平台委派時，需先核對授權；無人值守時保留原權限與核准。

---

### 圖 8｜目標與護欄：可獨立執行也需要可驗收

```mermaid
mindmap
  root((🎯 可獨立執行與驗收))
    目標
      完成後誰能做什麼
      目前現狀與基線
      什麼叫做完
    護欄
      什麼不能變
      哪些動作另需授權
      不可靠手段不能算過關
    證據
      用什麼判斷做到
      功能修正先重現再回歸
      研究與創作看材料與受眾
    邊界
      寫任務書不等於授權開工
      改權限或委派要先核對
      發現前提不成立就重估
```

**圖說**：目標決定「往哪裡走」，護欄決定「哪些路不能走」，證據決定「怎麼知道已經走到」。三者一起寫清楚，另一個 Agent 才可能獨立完成，你也才有辦法驗收。

**讀圖**：以功能修正為例，不能靠跳過測試、放鬆斷言或降低門檻來讓結果變綠；要重現原問題並補回歸測試。研究要寫清楚問題、決策依據與不確定性；創作則要交代受眾、用途與不可變的事實。這些要求都來自 [leader/SKILL.md](../leader/SKILL.md) 與 [leader/references/anatomy.md](../leader/references/anatomy.md)。

---

<a id="storage-analyzer"></a>
## 💽 storage-analyzer：清理磁碟

<img src="./assets/icons/storage-analyzer.svg" width="64" height="64" alt="storage-analyzer 圖示">

對 macOS、Windows、Linux 做一次唯讀儲存空間分析，把項目分成三色，產生可互動的本機 HTML 報告。**掃描全程唯讀；只請求分析不等於授權刪除。** 見 [storage-analyzer/SKILL.md](../storage-analyzer/SKILL.md)。

### 圖 9｜四個步驟與兩種報告模式

```mermaid
flowchart TD
  A["💽 磁碟空間<br/>不足或想了解<br/>用量"] --> B["1️⃣ 唯讀掃描<br/>scan.py 產生<br/>storage_scan<br/>.json"]
  B --> C["2️⃣ 分析與分級<br/>前 5 大、<br/>神秘大目錄、<br/>三色分類"]
  C --> D{"3️⃣ 要哪一種<br/>報告？"}
  D -->|"預設：互動清理"| E["server.py<br/>啟動本機服務<br/>127.0.0.1、<br/>隨機埠與<br/>隨機 token"]
  D -->|"只需分享或留存"| F["build_report.py<br/>產生靜態<br/>HTML<br/>無操作按鈕"]
  E --> G["📊 瀏覽器報告<br/>閱讀流<br/>總覽 →<br/>Top 5 →<br/>執行建議 →<br/>三色卡片 →<br/>長期建議"]
  F --> G
  G --> H["4️⃣ 對話摘要<br/>可釋放估算、<br/>最該先清<br/>2–3 項、<br/>最高風險一項"]
  E -.->|"明確授權＋<br/>網頁逐次確認"| I["依白名單與<br/>整批驗證<br/>執行清理"]
  I -.-> J["閒置 30 分鐘<br/>自動退出；<br/>Ctrl+C<br/>也可停止"]
  K["⚠️ 掃描全程<br/>唯讀；只請求<br/>分析不等於<br/>授權刪除"] -.-> B
  classDef read fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef report fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef action fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  classDef warn fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  class A,B,C,H read;
  class D,K warn;
  class E,F,G report;
  class I,J action;
```

**圖說**：Step 1 與 Step 2 全程唯讀；Step 3 預設用 `server.py` 開啟互動報告，只有使用者明確想要可分享或留存的唯讀檔時，才用 `build_report.py` 產生靜態 HTML；Step 4 在對話中給結論先行的摘要。

**讀圖**：互動報告啟動於 `127.0.0.1` 的隨機連接埠，帶本輪隨機 token，會自動開瀏覽器；閒置 30 分鐘會自動退出。靜態 HTML 沒有操作按鈕，因為 `file://` 頁面碰不到檔案系統。清理流程（綠色虛線）必須有明確授權，且網頁上的每次點選都會先跳出確認。

---

### 圖 10｜三色分級與可執行的操作

```mermaid
flowchart LR
  subgraph Tiers ["磁碟清理決策"]
    G["🟢 可自動清理<br/>純快取、暫存、<br/>可再生且<br/>不影響功能"]
    Y["🟡 需人工判斷<br/>含使用者資料<br/>或有判斷成本"]
    R["🔴 謹慎清理<br/>有決策但<br/>不建議手刪"]
    B["🔵 系統及其他<br/>正常應用、<br/>系統檔、<br/>零碎小檔"]
  end
  G --> G1["移到垃圾桶<br/>（可還原）"]
  G --> G2["直接刪除<br/>（需有<br/>trash_paths）"]
  Y --> Y1["在檔案管理器<br/>開啟"]
  Y --> Y2["僅安全子路徑<br/>可移到垃圾桶<br/>永不直接刪"]
  R --> R1["開啟位置或<br/>引導正常<br/>解除安裝"]
  R --> R2["不提供刪除<br/>或解除安裝<br/>按鈕"]
  B --> B1["只呈現在容量條<br/>不進三色<br/>清理卡"]
  classDef green fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  classDef yellow fill:#FEF9C3,stroke:#CA8A04,color:#713F12;
  classDef red fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  classDef blue fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  class G,G1,G2 green;
  class Y,Y1,Y2 yellow;
  class R,R1,R2 red;
  class B,B1 blue;
  style Tiers fill:#F8FAFC,stroke:#94A3B8,color:#334155
```

**圖說**：三色是「清理決策清單」，不是全盤點。只有存在「要不要動它」這個決策的項目才進三燈；日常在用的正常應用、系統檔案與零碎小檔歸入藍色「系統及其他」。

| 分級 | 放什麼 | 網頁上的操作 | 安全白名單的範圍 |
|---|---|---|---|
| 🟢 可自動清理 | 純快取、暫存、安裝殘留、可再生且不影響功能、不丟使用者資料 | 移到垃圾桶、直接刪除 | `rm` 只允許綠燈的 `trash_paths`；`trash` 也允許綠燈 `trash_paths` |
| 🟡 需人工判斷 | 含使用者資料或有判斷成本，例如離線影片、文件、專案裡的 `node_modules` | 在檔案管理器開啟；有核對過的安全子路徑時可移到垃圾桶，永不可直接刪除 | `trash` 另允許黃燈的 `trash_paths`；`open` 再允許黃燈的真實 `path` |
| 🔴 謹慎清理 | 重複安裝的應用、想解除安裝的大應用、執行中應用的核心資料 | 引導正常解除安裝、開啟位置；無刪除或解除安裝按鈕 | 不在刪除白名單；應用安裝目錄僅允許開啟 |
| 🔵 系統及其他 | 正常應用、系統檔案、大量零碎小檔案 | 只顯示在磁碟容量條 | 不需清理決策 |

**讀圖**：安全模型採三套白名單，權限由嚴到寬：`rm` 最嚴，只允許綠燈的 `trash_paths`；`trash` 允許綠燈與黃燈的 `trash_paths`；`open` 是非破壞性操作，再允許黃燈的真實 `path`。刪除請求會先驗證整個批次，限制在使用者目錄內，並拒絕主目錄、資料根目錄、連結與專案／worktree。被符號連結指向的目錄以 `clear_contents` 只清內容、保留目錄本身。詳細規則見 [storage-analyzer/SKILL.md](../storage-analyzer/SKILL.md)。

---

### 圖 11｜一次清理請求的驗證與批次處理

```mermaid
sequenceDiagram
  autonumber
  actor U as 👤 使用者
  participant P as 🖥️ 報告頁面
  participant S as 🐍 server.py
  participant A as 🛡️ 白名單與批次驗證
  participant O as 💻 作業系統
  U->>P: 點選「移到垃圾桶」或「直接刪除」
  P->>U: 跳出確認視窗
  U->>P: 確認
  P->>P: 停用同組的整組與單項按鈕
  P->>S: POST /action，附上 token 與路徑
  S->>S: 驗證 Host
  S->>A: 操作請求驗證 token
  A->>A: 先驗證整個批次：白名單、邊界與禁止路徑
  alt 批次未通過
    A-->>S: 拒絕整批，不呼叫任何檔案操作
    S-->>P: 回應 error
    P->>P: 恢復按鈕，保留全部剩餘路徑
  else 整批通過
    loop 依序處理每一項
      S->>O: 呼叫對應的檔案操作
      alt 該項成功
        O-->>S: 完成
        S->>S: 把該項加入 done
      else 該項失敗
        O-->>S: 錯誤
        S->>S: 保留既有的 done，不重做已完成項目
      end
    end
    S-->>P: 回應 ok、error 與 done 清單
    P->>P: 移除 done 的刪除按鈕，保留未完成項目
  end
  alt 網路斷線或未收到 done
    P-->>U: 顯示連線失敗，不宣稱已刪除
    U->>U: 重新掃描才能確認磁碟事實
  else 正常收到結果
    P-->>U: 顯示完成、部分完成或未完成項目
  end
  Note over P,S: 處理程序重啟不從舊頁面自動續刪；不能只看 ok=false 就當作全部沒處理。
```

**圖說**：送出清理請求後，伺服器先驗證整個批次；只有整批通過才會逐項呼叫作業系統。每成功一項才加入 `done`，因此部分失敗時仍能知道哪些已完成，未完成項目可在再次確認後重試。

**讀圖**：三個容易忽略的細節：第一，所有請求都會驗證 Host，操作請求再驗證 token；第二，請求執行中，同一組的整組與單項按鈕都會停用，避免重複處理；第三，若部分失敗，已完成的路徑會從後續請求移除，不能只看 `ok=false` 就把全部路徑當成沒處理過。若網路斷線而未收到 `done`，頁面只顯示連線失敗，不會宣稱已刪除。完整的狀態機與設定鎖序列另見 [STATES.md](../STATES.md)。

<a id="neat-freak"></a>
## 🧹 neat-freak：知識收尾

<img src="./assets/icons/neat-freak.svg" width="64" height="64" alt="neat-freak 圖示">

做完事後跑一次知識收尾，讓專案文件、Agent 規則檔案與記憶跟實際狀態對得上。預設只改當前專案；唯讀請求只給建議。見 [neat-freak/SKILL.md](../neat-freak/SKILL.md)。

### 圖 12｜五步知識收尾流程

```mermaid
flowchart TD
  T["🧹 說出潔癖、<br/>要求整理記憶，<br/>或使用 /neat"] --> S1["1️⃣ 先列全<br/>再判斷<br/>audit-inventory<br/>.sh<br/>唯讀盤點：<br/>git 狀態、<br/>根目錄、<br/>上級規則候選、<br/>專案文件與<br/>工作流程"]
  S1 --> S2["2️⃣ 找對不上<br/>比對本次改動、<br/>對話或 git<br/>diff；<br/>每個舊名稱<br/>搜全部知識<br/>檔案；<br/>核對<br/>sync-matrix"]
  S2 --> S3["3️⃣ 就地修正<br/>補現況、刪過期<br/>待辦與被推翻<br/>決定、同一事實<br/>只留一處、<br/>刪重複指標"]
  S3 --> S4["4️⃣ 整理記憶<br/>只在被點名或<br/>要求時；<br/>機器產生記憶<br/>唯讀，只走<br/>官方入口"]
  S4 --> S5["5️⃣ 核對與彙報<br/>每個檔判斷<br/>改不改、舊名<br/>再搜、指令路徑<br/>存在、連結<br/>沒斷、<br/>專案檢查<br/>跑一遍"]
  S5 --> R["📋 固定格式<br/>潔癖收尾完成／<br/>影響／改動新建<br/>待你確認／遺留"]
  G["⚠️ 唯讀請求<br/>只給建議<br/>不改檔；<br/>不擅自提交、<br/>stash 或覆蓋<br/>未提交變更"] -.-> S3
  H["✅ 授權內安全<br/>可逆的小修<br/>可直接做"] -.-> S3
  classDef trigger fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef step fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef memory fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef report fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  classDef warn fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  class T trigger;
  class S1,S2,S3,S5 step;
  class S4 memory;
  class R,H report;
  class G warn;
```

**圖說**：五步依序是：先看清楚有什麼、再找出知識與現實的落差、就地修正、必要時才整理記憶，最後重新核對並用固定格式彙報。第 4 步不是每次都做，只有使用者點名潔癖或要求整理記憶時才處理記憶。

**讀圖**：可信度由高到低是：**現在程式碼／設定／執行中的服務 ＞ 使用者本次對話明確說的決定 ＞ 文件 ＞ 記憶**。文件與記憶只是線索，不能單獨證明現狀；「已上線」要有部署紀錄或使用者實際網址回傳新內容，核對不了就標「未核對」。新建最小規則檔限 60 行；若專案已有 `CLAUDE.md` 或 `AGENTS.md`，以它為準。詳細規則見 [neat-freak/SKILL.md](../neat-freak/SKILL.md) 與 [sync-matrix.md](../neat-freak/references/sync-matrix.md)。

---

### 圖 13｜四種受眾的知識分流

```mermaid
flowchart LR
  K["💡 一條需要<br/>留下的知識"] --> Q{"誰會讀它？"}
  Q -->|"下一個在此<br/>專案工作的<br/>Agent"| R["📏 規則檔案<br/>CLAUDE.md、<br/>AGENTS.md、<br/>rules"]
  Q -->|"同事、下游<br/>與接手的人"| D["📘 README<br/>與 docs"]
  Q -->|"跨工作階段<br/>的 Agent 自己"| M["🧠 Agent 記憶"]
  Q -->|"回頭查歷史的人"| G["🗂 Git 歷史、<br/>changelog、<br/>事故記錄"]
  R --> R1["放：不告訴<br/>就會做錯的<br/>邊界、<br/>指令、約定、<br/>當前狀態"]
  D --> D1["放：怎麼用、<br/>怎麼工作、<br/>怎麼維運"]
  M --> M1["放：偏好、<br/>教訓、<br/>指向權威文件<br/>的短索引"]
  G --> G1["放：過程、<br/>單次事故、<br/>版本敘事"]
  R1 --> S["🎯 同一事實<br/>一處講全，<br/>其他位置放指標"]
  D1 --> S
  M1 --> S
  G1 --> S
  classDef src fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef ask fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef rule fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef docs fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef mem fill:#FCE7F3,stroke:#DB2777,color:#831843;
  classDef hist fill:#F1F5F9,stroke:#64748B,color:#0F172A;
  classDef goal fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  class K src;
  class Q ask;
  class R,R1 rule;
  class D,D1 docs;
  class M,M1 mem;
  class G,G1 hist;
  class S goal;
```

**圖說**：同一條知識先問「誰會讀」，再決定放哪裡：給 Agent 的規則、給人的說明、給跨工作階段 Agent 的記憶，以及給回頭查歷史的人。四條路最終都收斂到「同一事實一處講全，其他位置只放指標」。

**讀圖**：規則檔越長，Agent 越不照做，所以只留不告訴就會做錯的邊界與指令；機制細節放 `docs/`，歷史過程交給 git。Agent 記憶只在被點名整理記憶時處理，而且只留偏好、教訓與指向權威文件的短索引；機器產生的記憶不手改，只透過官方入口（例如 `/memories` 或設定）維護。交接內容寫進既有 README 或規則檔，不把私有工作階段或機器記憶當成交接。

---

### 圖 14｜刪除與清場的授權判斷

```mermaid
flowchart TD
  A["👤 使用者說了<br/>一句話"] --> B{"說的是哪一種？"}
  B -->|"明確要刪工作區、<br/>分支、工作樹<br/>或臨時檔"| V["🔎 核對三件事<br/>改動已合併<br/>並上線、<br/>工作區無<br/>未提交、<br/>要刪的內容<br/>沒有別處找不到"]
  V --> C{"都在授權內<br/>且三項成立？"}
  C -->|"是"| D["✅ 直接做，<br/>彙報不再問"]
  C -->|"否"| E["📋 列出<br/>具體項目與<br/>理由再問"]
  B -->|"說整理文件與記憶，<br/>或只是唯讀請求"| F["📝 只同步、<br/>列候選或<br/>給建議，<br/>不刪檔"]
  B -->|"其他高風險動作：<br/>改名、停服務、<br/>動權限金鑰、<br/>不可逆遷移、<br/>對外發訊"| G["⏸️ 沒有明確<br/>授權只列待決"]
  N["⚠️ 舊、大、<br/>被 ignore、<br/>工作階段結束<br/>都不能單獨<br/>證明可刪；<br/>無版本管理時<br/>除非點名<br/>否則先列候選"] -.-> V
  classDef user fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef decide fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef check fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef ok fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  classDef pause fill:#F1F5F9,stroke:#64748B,color:#0F172A;
  classDef warn fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  class A user;
  class B,C decide;
  class V,E check;
  class D,F ok;
  class G pause;
  class N warn;
```

**圖說**：說清楚要刪的是工作區、分支、工作樹或臨時檔，才是刪除授權；說「整理文件與記憶」是同步，不是刪檔。有明確授權且三項核對都成立時，直接完成並彙報，不再重複詢問；超出授權或含有別處找不到的內容，就列出具體項目與理由再問。

**讀圖**：其他高風險動作（改名、停服務、動權限金鑰、不可逆遷移、對外發訊）若沒有明確授權，只列待決。舊、大、被 `.gitignore` 忽略或工作階段結束，都不能單獨證明某個東西可以刪。沒看到授權或含唯一內容時，寧可列清楚再問，也不要自行判斷。依據：[neat-freak/SKILL.md](../neat-freak/SKILL.md)。

---

<a id="hv-analysis"></a>
## 🔭 hv-analysis：橫縱研究

<img src="./assets/icons/hv-analysis.svg" width="64" height="64" alt="hv-analysis 圖示">

對一個產品、公司、概念或人物做「縱向時間線 × 橫向競爭地圖」的深入研究，產出可交付的 PDF 或 Markdown 報告。見 [hv-analysis/SKILL.md](../hv-analysis/SKILL.md)。

### 圖 15｜雙軸研究的查證與交會

```mermaid
flowchart TD
  A["🔭 研究問題<br/>與對象類型<br/>產品、公司、<br/>概念或人物"] --> B["🕰️ 縱向線<br/>從誕生到今天<br/>的因果故事：<br/>版本、決策、<br/>策略轉向等"]
  A --> C["🗺️ 橫向線<br/>今天的競爭<br/>地圖：競品、<br/>替代方案、<br/>定位與比較"]
  A --> D["🗣️ 使用者<br/>真實聲音<br/>實際使用者的<br/>經驗、評價<br/>與抱怨"]
  B --> E["🏷️ 證據標示<br/>與一手來源表<br/>單一來源、<br/>有分歧、暫缺、<br/>推斷；記下<br/>URL、<br/>發生時間、<br/>發布時間、<br/>來源性質、<br/>查閱日期"]
  C --> E
  D --> E
  B --> F["✨ 橫縱交會<br/>歷史如何塑造<br/>今天位置、<br/>優勢與劣勢來源<br/>三個劇本與<br/>可觀察訊號"]
  C --> F
  D --> F
  E --> G["🧭 查夠了再寫<br/>對照<br/>references/<br/>schema.json<br/>檢查缺漏"]
  F --> G
  G --> H["📝 寫作：<br/>節奏、<br/>前後呼應、<br/>章節小標<br/>刪套話與<br/>無來源的<br/>具體事實，<br/>查不到寫<br/>「該資訊暫缺」"]
  H --> I["📑 報告結構<br/>一句話定義 →<br/>縱向分析 →<br/>橫向分析 →<br/>橫縱交會洞察<br/>→ 資訊來源"]
  classDef start fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef axis fill:#EDE9FF,stroke:#7C3AED,color:#4C1D95;
  classDef evidence fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef insight fill:#CCFBF1,stroke:#0D9488,color:#134E4A;
  classDef check fill:#FCE7F3,stroke:#DB2777,color:#831843;
  classDef output fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  class A start;
  class B,C,D axis;
  class E evidence;
  class F insight;
  class G,H check;
  class I output;
```

**圖說**：研究同時從三條線取得材料：縱向線解釋「怎麼走到今天」，橫向線回答「今天站在哪裡」，使用者真實聲音補上實際體驗。三線匯入兩個地方：一是整理證據強弱與一手來源表，二是形成橫縱交會的新判斷；查夠了才進入寫作。

| 研究對象 | 縱向分析側重 | 橫向分析側重 |
|---|---|---|
| 產品 | 版本演進、技術路線、使用者成長、關鍵決策 | 功能、效能、體驗、定價 |
| 公司 | 創辦團隊、募資、策略轉向、組織、關鍵人事 | 商業模式、市占、營收、組織 |
| 概念 | 誰提出、基於什麼理論需求、怎麼流行、爭論演變 | 與相近概念的區別、適用情境、陣營論證 |
| 人物 | 經歷、職涯、關鍵決定、公開發言變化 | 同領域他人對比、做事方式、成就、影響力、路線 |

**讀圖**：每一條具體事實都要能追溯到來源，並標示證據強弱：單一來源、有分歧、暫缺或推斷。刪掉「首先、其次、綜上所述、值得注意的是」等套話，以及「賦能、抓手、打造閉環」等空洞詞；沒有來源的具體事實不寫，查不到就寫「該資訊暫缺」。篇幅由節點數與證據密度撐起：縱向約 6,000–15,000 字、橫向約 3,000–10,000 字、交會約 1,500–3,000 字，全文約 10,000–30,000 字；證據少就寫短並標缺口，不用重複填字。

---

### 圖 16｜報告交付管線

```mermaid
flowchart LR
  M["📝 Markdown<br/>原稿<br/>研究時間、<br/>所屬領域、<br/>研究對象類型"] --> Q{"要交付哪種<br/>格式？"}
  S["📚 第五章<br/>資訊來源<br/>有序列表：<br/>標題、URL、<br/>發布日期、<br/>來源性質、<br/>查閱日期"] -.-> Q
  Q -->|"PDF"| P["md_to_pdf.py<br/>input.md<br/>output.pdf<br/>同時產生<br/>PDF 與 HTML"]
  Q -->|"HTML"| H["md_to_pdf.py<br/>input.md<br/>output.html<br/>只產 HTML，<br/>不需<br/>WeasyPrint"]
  Q -->|"只要 Markdown"| D["📤 直接交原稿"]
  Q -->|"Obsidian"| O["🗂️ 存到指定<br/>vault 後<br/>讀回核對"]
  P --> V["👀 實際開啟<br/>產物核對<br/>標題、中文、<br/>表格與分頁"]
  H --> V
  V --> R["📦 交付 PDF<br/>（可同時保留<br/>同名 .md）"]
  V --> R2["📦 交付 HTML"]
  classDef input fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef decide fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef cmd fill:#EDE9FF,stroke:#7C3AED,color:#4C1D95;
  classDef direct fill:#F1F5F9,stroke:#64748B,color:#0F172A;
  classDef check fill:#FCE7F3,stroke:#DB2777,color:#831843;
  classDef output fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  class M,S input;
  class Q decide;
  class P,H cmd;
  class D,O direct;
  class V check;
  class R,R2 output;
```

**圖說**：先完成 Markdown 原稿與第五章的有序列表來源，再依需求選擇交付格式。PDF 與 HTML 都由 `md_to_pdf.py` 產出；輸出 PDF 時會同時產生一份 HTML，預設也保留同名 Markdown 原稿。任何格式交付前都要實際開啟核對，不能只憑指令成功就宣稱完成。

**讀圖**：環境需求是：HTML 需要 `markdown`；PDF 還需要 `weasyprint` 與 Pango。範例指令為 `"$HV_PYTHON" "$HV_SKILL_DIR/scripts/md_to_pdf.py" input.md output.pdf --title "研究對象名稱" --author "報告作者"`，作者未給時可省略 `--author`。若第三方市集只提供 `SKILL.md` 而沒有腳本，應從官方儲存庫取得完整目錄，或告知只能先交 Markdown，不能假稱 PDF 已產生。檔名慣例為 `[研究對象]_橫縱分析報告.pdf`／同名 `.md`，存到工作目錄或指定位置。

---

<a id="khazix-writer"></a>
## ✍️ khazix-writer：長文寫作

<img src="./assets/icons/khazix-writer.svg" width="64" height="64" alt="khazix-writer 圖示">

用卡茲克的口吻與節奏撰寫長文。流程是先檢查選題、分清哪些素材必須由你提供、選對文章原型寫作，最後通過四層自檢才交付。見 [khazix-writer/SKILL.md](../khazix-writer/SKILL.md)。

### 圖 17｜四步寫作流程

```mermaid
flowchart TD
  A["📄 素材與想法"] --> B["1️⃣ 理解素材<br/>與 HKR 選題<br/>H 有趣懸念、<br/>K 資訊量、<br/>R 情緒共鳴"]
  B --> C{"HKR 至少<br/>中兩項？"}
  C -->|"只中一項或零項"| D["💬 主動溝通，<br/>調整選題或角度"]
  D -.-> B
  C -->|"三項兼備的 S 級，<br/>或至少兩項"| E["2️⃣ 分清<br/>材料來源"]
  E --> E1["必須來自使用者<br/>第一手觀察與<br/>真實經歷、<br/>核心創意角度、<br/>情緒真實表達、<br/>把資料寫成<br/>對人的同理心"]
  E --> E2["可放手讓<br/>AI 幫忙<br/>找證據佐證、<br/>找類比、<br/>按角度擴寫、<br/>補充學科背景、<br/>梳理邏輯結構"]
  E1 --> F{"缺少關鍵素材？"}
  F -->|"是"| G["🙋 一次問完<br/>最多三個問題"]
  G --> H["依回覆補素材，<br/>仍不編造<br/>第一人稱實測、<br/>購買、對話<br/>或情緒"]
  H --> I
  F -->|"否，或使用者<br/>要直接寫"| I["3️⃣ 選擇文章<br/>原型寫作<br/>五種原型<br/>見圖 19"]
  I --> J["4️⃣ 依四層<br/>自檢與交付<br/>見圖 18"]
  J --> K["📤 預設只交<br/>正文"]
  classDef input fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef step fill:#FCE7F3,stroke:#DB2777,color:#831843;
  classDef decide fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef human fill:#CCFBF1,stroke:#0D9488,color:#134E4A;
  classDef output fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  class A input;
  class B,E,I,J step;
  class C,F decide;
  class D,E1,E2,G,H human;
  class K output;
```

**圖說**：先過 HKR 選題：Happy（有趣懸念）、Knowledge（資訊量）、Resonance（情緒共鳴）；三項兼備是 S 級，至少兩項才及格，只中一項或零項要主動溝通調整。接著分清哪些內容必須由你提供、哪些可由 AI 補強；素材不足時一次問完最多三個問題，再依回覆寫作。

**讀圖**：AI 可以幫你找證據、找類比、按角度擴寫、補充學科背景與梳理結構，但不能編造你的第一人稱經歷、實測、購買、對話或情緒。使用者要求直接寫時，只用給定與可查的材料，可留少量括號待補標記（刪掉上下文後仍要讀得通），並在初稿標明需要確認的地方。數字、日期、引語與產品功能來源不足時先核對；核對不了就不寫或標明。交付時預設只交正文，不附品質檢查報告；使用者要求時才簡短說明，必要時在正文後補最多兩三句必知事項。

---

### 圖 18｜四層自檢漏斗

```mermaid
flowchart TD
  A["📝 初稿"] --> L1["第一層・<br/>事實和出處<br/>不編造第一人稱<br/>經歷、實測、<br/>購買、對話<br/>或感受；<br/>核對數字、<br/>日期、名稱、<br/>原話；<br/>原文引語、<br/>程式碼、網址、<br/>時間、比例<br/>與 Prompt<br/>不為統一口氣<br/>改寫"]
  L1 --> Q1{"通過？"}
  Q1 -->|"否"| L1
  Q1 -->|"是"| L2["第二層・風格<br/>口頭禪、開頭、<br/>節奏、結構、<br/>口語、照搬、<br/>密度；風格手法<br/>不設數量指標"]
  L2 --> Q2{"通過？"}
  Q2 -->|"否"| L2
  Q2 -->|"是"| L3["第三層・內容<br/>觀點有例證、<br/>知識順手、<br/>升維自然、<br/>站到對面；<br/>依文章原型<br/>檢查材料，<br/>多案例依目的<br/>排序"]
  L3 --> Q3{"通過？"}
  Q3 -->|"否"| L3
  Q3 -->|"是"| L4["第四層・活人感<br/>溫度、獨特、<br/>姿態、心流；<br/>找出 AI 味重<br/>的段落，<br/>用更口語、<br/>更私人、<br/>更不完美的<br/>方式重寫"]
  L4 --> Q4{"讀完像活人<br/>寫的？"}
  Q4 -->|"否"| L4
  Q4 -->|"是"| K["📤 交付：<br/>預設只交正文"]
  N["使用者要求時<br/>才附簡短<br/>修改說明；<br/>預設不附<br/>品質檢查報告"] -.-> K
  classDef layer1 fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
  classDef layer2 fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef layer3 fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
  classDef layer4 fill:#CCFBF1,stroke:#0D9488,color:#134E4A;
  classDef output fill:#DCFCE7,stroke:#16A34A,color:#14532D;
  classDef note fill:#F1F5F9,stroke:#64748B,color:#0F172A;
  class L1 layer1;
  class L2 layer2;
  class L3 layer3;
  class L4 layer4;
  class K output;
  class N note;
```

**圖說**：四層由最硬的事實規則，逐步走到最主觀的閱讀感受。**前一層沒過，先修正再重讀，不要跳過**；只有全部通過才交付。每一層的「否」都回到同一層重讀，不是退回重寫整篇。

**讀圖**：第一層是事實與出處，任何第一人稱經歷、實測、購買、對話、感受都不能編造；原文引語、程式碼、網址、時間、比例與 Prompt 也不為了統一語氣而改寫。第二層看風格手法是否自然，不設數量指標，寧可自然也不要硬湊。第三層依文章原型檢查材料是否到位；第四層沒有機械修法，只有讀起來是否像真人。依據：[quality-check.md](../khazix-writer/references/quality-check.md)。

---

### 圖 19｜五種文章原型

```mermaid
mindmap
  root((✍️ 五種文章原型))
    調查實驗型
      核心是「我替你去做了<br/>這件事」
      過程敘事與發現層層遞進
    產品體驗型
      核心是「跟我一起玩」
      場景演示與真實感受
    現象解讀型
      核心是「你注意到了嗎？<br/>背後是什麼？」
      觀察 → 好奇 →<br/>研究 → 哲學升維
    工具推薦型
      核心是「我發現了<br/>一個好東西」
      個人故事鋪墊 →<br/>工具展示 →<br/>效果驚豔
    方法論分享型
      核心是「我把壓箱底的<br/>東西掏給你了」
      每節給可執行行動建議
      坦誠學習成本、時間曲線<br/>與常見失敗點
      開頭謙遜鋪墊，<br/>結尾回扣所有行動點<br/>並昇華
```

**圖說**：同一個題材可以寫成不同原型，重點是選對讀者期待與材料結構。`SKILL.md` 列出五種原型，本圖以它為準；`references/content_methodology.md` 只列其中四種，沒有「方法論分享型」。

**讀圖**：調查實驗型重在「替讀者去做了這件事」的過程與層層發現；產品體驗型重在有場景、有真實感受的「一起玩」；現象解讀型從觀察、好奇、研究一路升維到哲學思考；工具推薦型用個人故事鋪墊，再展示工具與驚豔效果；方法論分享型每節都要有可執行行動建議，坦誠說出學習成本、時間曲線與常見失敗點，開頭謙遜鋪墊、放下「我來教你」的姿態，結尾回扣所有行動點並昇華。

---

<a id="data"></a>
## 📊 資料圖表

### 圖 20｜六個 Skill 的 Markdown 篇幅分布

```mermaid
pie showData
  title 六個 Skill 的 Markdown 行數占比（共 2242 行）
  "khazix-writer" : 874
  "neat-freak" : 431
  "agent-cast" : 356
  "storage-analyzer" : 254
  "hv-analysis" : 209
  "leader" : 118
```

**圖說**：這是本儲存庫六個 Skill 目錄下所有 Markdown 文件的實際行數分布，統計日期為 2026-12-26。`khazix-writer` 占比最高，因為它包含風格範例庫與內容方法論；`leader` 最精簡。這只呈現文件篇幅，**不代表品質、重要性或執行複雜度**。

| Skill | Markdown 檔數 | 行數 | 占比 |
|---|---:|---:|---:|
| `khazix-writer` | 4 | 874 | 39.0% |
| `neat-freak` | 5 | 431 | 19.2% |
| `agent-cast` | 8 | 356 | 15.9% |
| `storage-analyzer` | 4 | 254 | 11.3% |
| `hv-analysis` | 1 | 209 | 9.3% |
| `leader` | 3 | 118 | 5.3% |
| **合計** | **25** | **2242** | **100.0%** |

**讀圖**：統計範圍是每個 Skill 目錄內所有 `.md` 檔，包含 `SKILL.md`、`references/`、`scenes/` 與 `agent-cast/README.md`；不含儲存庫根目錄的 `README.md`、本指南本身與其他說明文件。行數包含空白行，以 UTF-8 文字檔的換行數計算；百分比四捨五入到小數第一位，加總可能因進位略有出入。若之後在 Skill 目錄內增刪文件，或修改既有文件的圖表，請重新統計並同步更新圓餅圖與表格。

---

<a id="more"></a>
## 🔗 延伸圖解

- [STATES.md](../STATES.md)：磁碟清理的狀態流轉（圖 S1），以及 `agent-cast` 設定與狀態的原子寫入序列（圖 S2）。
- [agent-cast/README.md](../agent-cast/README.md)：五種場景怎麼選（圖 A1）與一次多模型協作流程（圖 A2）。
- [README.md](../README.md)：本頁的精選圖解 R1–R3、安裝方式與各 Skill 的快速入口。
- [AGENTS.md](../AGENTS.md)：新增或修改視覺化文件時的維護慣例與驗證方式。

## ✅ 圖表驗證

本儲存庫的 Mermaid 區塊以 `@mermaid-js/mermaid-cli@11`（`mmdc 11.17.1`）搭配本機 Chrome 實際渲染驗證，並確認輸出 SVG 格式合法；六個 SVG 圖示與主視覺橫幅通過 XML 解析檢查。在 GitHub 上會由原生 Mermaid 渲染；若你的檢視器不支援，請以 GitHub 頁面或支援 Mermaid 的編輯器閱讀。
