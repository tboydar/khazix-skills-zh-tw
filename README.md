<div align="center">

**繁體中文（台灣）** · [English](./README.en.md)

# 🧰 Khazix Skills（台灣正體中文版）

#### 把卡茲克開源的 AI Skill 整理成台灣使用者讀得順、用得上的 zh-TW 版本

<img src="./docs/assets/khazix-hero.svg" alt="Khazix Skills 台灣正體中文版：六個 MIT 授權的 Agent Skill" width="100%">

[![License](https://img.shields.io/badge/License-MIT-3B82F6?style=for-the-badge)](./LICENSE)
[![Validate skills](https://github.com/tboydar/khazix-skills-zh-tw/actions/workflows/validate.yml/badge.svg)](https://github.com/tboydar/khazix-skills-zh-tw/actions/workflows/validate.yml)
[![Skills](https://img.shields.io/badge/Skills-6-10B981?style=for-the-badge)](#-skills)
[![Language](https://img.shields.io/badge/Language-zh--TW%20%2F%20%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-0EA5E9?style=for-the-badge)](#-本地化說明)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-8B5CF6?style=for-the-badge)](https://agentskills.io)

![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-D97706?style=flat-square&logo=anthropic&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-Skill-10B981?style=flat-square&logo=openai&logoColor=white)
![40+ Agents](https://img.shields.io/badge/40%2B_Agents-Compatible-3B82F6?style=flat-square)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Visual%20Guide-0EA5E9?style=flat-square)](https://tboydar.github.io/khazix-skills-zh-tw/visual-guide.html)
[![Unit tests](https://img.shields.io/badge/unittest-60%20tests-3B82F6?style=flat-square)](https://github.com/tboydar/khazix-skills-zh-tw/actions/workflows/validate.yml)

</div>

這份是非官方台灣正體中文（`zh-TW`）本地化版本，來源為 [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills)（上游 commit `ccc441b85914c02d72455ab00bbe0e79b755dcb3`）。原本六個 MIT 授權的 Skill 全部保留，內容以台灣用語與正體中文重新整理，並同步調整說明文件、測試與評測素材。

這裡的每個 Skill 都是 Agent 能直接載入的結構化指令集，遵循 [Agent Skills](https://agentskills.io) 開放標準。Claude Code、Codex、Qoder、Kimi Code、iFlow、CodeBuddy、Cursor 等 40+ 支援該標準的 Agent 都能安裝。

---

## 📋 目錄

| 名字 | 一句話 | 講解 |
|---|---|---|
| 🎭 [**agent-cast（多模型協作）**](#-agent-cast多模型協作) | 讓你正在用的 AI 助手，隨時叫電腦上安裝的其他 AI 一起想方案、審查方案、動手做事、檢查改動 | [詳細說明](./agent-cast/README.md) |
| 🧭 [**leader（目標設定）**](#-leader目標設定) | 幫你把一句模糊的想法整理成清楚的**目標**，讓 AI 能自己執行幾小時到完成 | — |
| 💽 [**storage-analyzer（清理磁碟）**](#-storage-analyzer清理磁碟) | 一句話掃描 Mac / Windows / Linux 整台電腦的磁碟，用三色分級提供清理決策，在網頁上一鍵移到資源回收筒 | [上游微信公眾號文章](https://mp.weixin.qq.com/s/NyOMIlOD986OC4SI9vmxlA) |
| 🧹 [**neat-freak（潔癖）**](#-neat-freak潔癖) | 做完事跑一下 `/neat`，自動同步專案文件、CLAUDE.md、Agent 記憶，並檢查規則有沒有被確實遵守 | [上游微信公眾號文章](https://mp.weixin.qq.com/s/tg1wd-iN2gWHWhXdY0faeg) |
| 🔭 [**hv-analysis（橫縱分析法）**](#-hv-analysis橫縱分析法) | 想了解一個產品、公司或概念是怎麼回事，交給它，產出一份萬字 PDF 研究報告 | [上游微信公眾號文章](https://mp.weixin.qq.com/s/Y_uRMYBmdLWUPnz_ac7jWA) |
| ✍️ [**khazix-writer（卡茲克寫作）**](#-khazix-writer卡茲克寫作) | 安裝之後，Agent 會用卡茲克的口吻和節奏撰寫長文 | [上游微信公眾號文章](https://mp.weixin.qq.com/s/AtxGrii_K-nzkwUM9SNhEg) |

> 講解連結是上游作者的微信公眾號原文（簡體中文）；本儲存庫的說明與 Skill 內容已轉成台灣正體中文。

---

## 🗺 視覺化導覽

完整的 **20 張 Mermaid 圖解、圖說與數據圖表**，以及原創 SVG 圖示的說明，請見 **[視覺化圖解 docs/visual-guide.md](./docs/visual-guide.md)**；也可以直接閱讀 [線上視覺化導覽](https://tboydar.github.io/khazix-skills-zh-tw/visual-guide.html)（由 GitHub Pages 提供，Mermaid 會在瀏覽器渲染）。以下是六個 Skill 的圖示與三張精選圖解。

<table>
<tr>
<td align="center" width="33%"><a href="./docs/visual-guide.md#agent-cast"><img src="./docs/assets/icons/agent-cast.svg" width="64" height="64" alt="agent-cast 圖示"></a><br><a href="./agent-cast/README.md"><b>agent-cast</b></a><br><sub>多模型協作</sub></td>
<td align="center" width="33%"><a href="./docs/visual-guide.md#leader"><img src="./docs/assets/icons/leader.svg" width="64" height="64" alt="leader 圖示"></a><br><a href="./leader/SKILL.md"><b>leader</b></a><br><sub>目標設定</sub></td>
<td align="center" width="33%"><a href="./docs/visual-guide.md#storage-analyzer"><img src="./docs/assets/icons/storage-analyzer.svg" width="64" height="64" alt="storage-analyzer 圖示"></a><br><a href="./storage-analyzer/SKILL.md"><b>storage-analyzer</b></a><br><sub>清理磁碟</sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./docs/visual-guide.md#neat-freak"><img src="./docs/assets/icons/neat-freak.svg" width="64" height="64" alt="neat-freak 圖示"></a><br><a href="./neat-freak/SKILL.md"><b>neat-freak</b></a><br><sub>知識收尾</sub></td>
<td align="center" width="33%"><a href="./docs/visual-guide.md#hv-analysis"><img src="./docs/assets/icons/hv-analysis.svg" width="64" height="64" alt="hv-analysis 圖示"></a><br><a href="./hv-analysis/SKILL.md"><b>hv-analysis</b></a><br><sub>橫縱研究</sub></td>
<td align="center" width="33%"><a href="./docs/visual-guide.md#khazix-writer"><img src="./docs/assets/icons/khazix-writer.svg" width="64" height="64" alt="khazix-writer 圖示"></a><br><a href="./khazix-writer/SKILL.md"><b>khazix-writer</b></a><br><sub>長文寫作</sub></td>
</tr>
</table>

### 圖 R1｜六個 Skill 的能力地圖

```mermaid
flowchart TB
  subgraph Think ["想清楚再動手"]
    direction LR
    L["🧭 leader<br/>把一句話拆成<br/>可驗收的任務書"]
    H["🔭 hv-analysis<br/>縱向歷史 ×<br/>橫向競爭地圖"]
  end
  subgraph Make ["產出與協作"]
    direction LR
    A["🎭 agent-cast<br/>請其他模型<br/>出主意、審查<br/>或接手"]
    W["✍️ khazix-<br/>writer<br/>用卡茲克的<br/>口吻寫長文"]
  end
  subgraph Care ["照顧專案與環境"]
    direction LR
    S["💽 storage-<br/>analyzer<br/>三色分級，找出<br/>能釋放的空間"]
    N["🧹 neat-freak<br/>同步文件、規則<br/>與記憶"]
  end
  L -.->|"交辦任務"| A
  A -.->|"驗收後同步知識"| N
  H -.->|"查證素材"| W
  classDef think fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
  classDef make fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef care fill:#CCFBF1,stroke:#0D9488,color:#134E4A;
  class L,H think;
  class A,W make;
  class S,N care;
  style Think fill:#F0F9FF,stroke:#7DD3FC,color:#075985
  style Make fill:#FAF5FF,stroke:#C4B5FD,color:#4C1D95
  style Care fill:#F0FDFA,stroke:#5EEAD4,color:#115E59
```

**圖說**：六個 Skill 可依主要作用分成「想清楚」、「產出與協作」及「照顧專案與環境」三組。虛線只是常見的串接例子：`leader` 的任務書可交給 `agent-cast` 執行，驗收後用 `neat-freak` 收尾；`hv-analysis` 查證過的素材也能拿來寫作。這是概念分工，不是強制順序，每個 Skill 都能獨立使用。

### 圖 R2｜我現在該用哪一個 Skill？

```mermaid
flowchart LR
  Q{"今天想完成<br/>什麼？"}
  Q -->|"想法模糊，<br/>不知道怎麼交代"| L["🧭 leader<br/>先寫出目標、<br/>約束與完成條件"]
  Q -->|"想了解一個產品、<br/>公司、概念或人物"| H["🔭 hv-analysis<br/>查證後產出<br/>橫縱分析報告"]
  Q -->|"想請另一個模型<br/>出主意、審查或接手"| A["🎭 agent-cast<br/>提方案、看方案<br/>交辦、審改動<br/>或問問"]
  Q -->|"想把題材<br/>寫成長文"| W["✍️ khazix-<br/>writer<br/>先檢查 HKR<br/>選題與素材"]
  Q -->|"電腦空間不夠，<br/>想先看什麼佔位"| S["💽 storage-<br/>analyzer<br/>唯讀掃描，<br/>再決定要不要<br/>清理"]
  Q -->|"剛改完，想同步<br/>文件、規則或記憶"| N["🧹 neat-freak<br/>核對實際變更<br/>與知識是否一致"]
  Q -->|"只是想安裝"| I["📦 安裝方式<br/>看下方說明<br/>或視覺指南的<br/>安裝路線圖"]
  classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
  classDef skill fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
  classDef plain fill:#F1F5F9,stroke:#64748B,color:#0F172A;
  class Q decision;
  class L,H,A,W,S,N skill;
  class I plain;
```

**圖說**：從你手上想完成的事出發，選一個最接近的入口。它們也能接力：例如先請 `leader` 釐清目標，再叫 `agent-cast` 請另一個模型審查或交辦，改完後用 `neat-freak` 同步知識。

### 圖 R3｜安裝與第一次使用

```mermaid
sequenceDiagram
  autonumber
  actor U as 👤 你
  participant A as 🤖 AI 助手
  participant G as 🐙 GitHub 儲存庫
  participant D as 📁 本機 Skill 目錄
  U->>A: 用 GitHub 連結幫我安裝某個 Skill
  A->>G: 讀取指定的完整 Skill 資料夾
  G-->>A: SKILL.md、scripts、references 等配套檔
  A->>D: 放進 Claude Code 或 Agent Skills 目錄
  A-->>U: 回報已安裝完成，必要時重新載入
  U->>A: 開新對話，用自然語言或 /指令 提出需求
  A->>D: 載入 SKILL.md 與配套檔
  A-->>U: 執行任務並產出結果
  Note over U,D: 外掛與手動擇一；一定要放整個資料夾，不能只複製 SKILL.md。
```

**圖說**：口說安裝最省事；若想一次裝好六個並跟著版本更新，Claude Code 與 Codex 也提供外掛安裝。無論哪種方式，都要保留完整資料夾。各工具的目錄與更新指令見下方[安裝方式](#-安裝方式)，或[視覺指南的安裝路線圖](./docs/visual-guide.md#overview)。

---

## 📦 安裝方式

在 Claude Code、Codex 等支援 Agent Skills 的工具裡，直接說：

```text
幫我安裝這個 skill：https://github.com/tboydar/khazix-skills-zh-tw/tree/main/<skill-name>
```

把 `<skill-name>` 換成你想安裝的那一個，例如 `agent-cast`、`leader`、`neat-freak`。Agent 會自己 clone 到對應目錄，不需要你傷腦筋路徑。

安裝時要把整個 Skill 資料夾一起放進去，不要只複製單一個 `SKILL.md`，裡面還有配套腳本和參考資料，只看文字檔無法運作。另外，掃描磁碟、連網查證、產生檔案這些能力都需要 Agent 有讀寫檔案和上網權限，純網頁聊天框無法使用；要用哪個模型或搜尋工具都可以，不限定廠商。

手動安裝時，把整個目錄放進 Agent 讀取的 skills 目錄：

| 工具 | 所有專案可用 | 只在某個專案裡用 |
|---|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` | `.claude/skills/<skill-name>/` |
| Codex、Gemini CLI、GitHub Copilot 等 | `~/.agents/skills/<skill-name>/` | `.agents/skills/<skill-name>/` |

也可以把全部六個 Skill 當成一個外掛安裝，之後跟著版本更新。在 Claude Code 裡輸入：

```text
/plugin marketplace add tboydar/khazix-skills-zh-tw
/plugin install khazix-skills-zh-tw@khazix-skills-zh-tw
```

更新：在 `/plugin` 的 Installed 裡選 `khazix-skills-zh-tw` 點 Update now，或在終端機執行 `claude plugin update khazix-skills-zh-tw@khazix-skills-zh-tw`。第三方外掛目錄預設不會自動更新，想省事的話，在 `/plugin` 的 Marketplaces 裡選 `khazix-skills-zh-tw`，開啟 Enable auto-update。

Codex 在終端機執行：

```bash
codex plugin marketplace add tboydar/khazix-skills-zh-tw
codex plugin add khazix-skills-zh-tw@khazix-skills-zh-tw
```

更新：`codex plugin marketplace upgrade khazix-skills-zh-tw`。

透過外掛安裝的 Skill 會帶 `khazix-skills-zh-tw:` 前綴（例如 `khazix-skills-zh-tw:leader`）。外掛和手動複製請選一種就好，不要兩邊都裝，免得清單出現兩份相同的 Skill。

想直接下載壓縮檔或查看版本紀錄，請到 [Releases](https://github.com/tboydar/khazix-skills-zh-tw/releases)，版本與在地化修訂紀錄另見 [CHANGELOG.md](./CHANGELOG.md)。有些第三方市場同步較慢，或會漏掉裡面的腳本和資料，完整版都以這個儲存庫和 Release 為準。

---

## ✨ Skills

<a id="-skills"></a>

<table>
<tr><td>

### 🎭 agent-cast（多模型協作）

> *「別讓同一個模型自己寫、自己審、自己拍板。需要時請另一個模型過來配合，最終決定權還在你正在使用的主要助手手上。」*

讓你正在使用的 AI 程式設計助手，隨時呼叫電腦上安裝的其他 AI 工具過來配合：一起獨立提出方案、幫忙挑毛病、接手一項工作在獨立目錄裡撰寫，或是在改完程式碼後審查一遍。你只要開口，要找誰、怎麼交代、回來怎麼核對，主要助手會自己處理好。

**平時怎麼用**

- 「這個方案也讓 Gemini 獨立提一份」：各自提出思路，主要助手核對後整合成一份給你
- 「讓 GPT 看看我的方案」：幫忙找漏洞和風險，說說換成它會怎麼做
- 「這部分交給 Codex 來做」：給它一份乾淨的獨立副本執行，不動目前檔案，驗收沒問題再合併進來
- 「讓 GPT 審一下剛才的改動」：自動帶入未提交的改動和新增檔案，依嚴重程度列出問題，主要助手回到程式碼核對後再處理
- 「問問 Gemini 怎麼看」：卡關或不確定時聽聽另一個模型的意見；同時選兩個模型就會並行獨立查看、互不干擾

**裝好就能用，也能隨時擴充**

- 只需要 Python 3.9+，沒有外部相依套件。第一次使用會自動掃描本機已安裝的命令列工具，需要誰就直接呼叫，不必事先費工設定。
- 內建 15 種工具的自動識別：Codex、Claude Code、Antigravity、智譜 ZCode、OpenClaw，以及透過 ACP 協定串接的 Gemini CLI、Grok Build（原 Cursor）、OpenCode、Hermes Agent、pi、DeepSeek Harness、CodeBuddy、Qwen Code、Kimi Code、MiniMax Code。
- 預設設定隨時可以調整（更換模型、修改思考深度、調整優先順序），也支援自訂場景，或把你自己的 Agent 接進來做延伸開發。

**幾點說明**

- macOS / Linux / Windows 都能使用（需要 Python 3.9+）：15 種工具都在 macOS 上實機測試過，Windows 和 Linux 已做跨平台調校並通過三端測試。要注意的是，被呼叫來配合的工具必須先安裝好命令列版本並登入，只有網頁版不行。
- 唯讀場景靠提示約束加上事後比對目錄，不是系統層級的硬隔離，**不要拿它審查來歷不明的外部程式碼或陌生儲存庫**。
- 設定存在 `~/.config/agent-cast/`，多個助手共用一份，裡面不儲存任何金鑰。

→ [SKILL.md](./agent-cast/SKILL.md) · [詳細說明](./agent-cast/README.md) · [自訂與延伸開發](./agent-cast/references/extend.md)

</td></tr>
</table>

<table>
<tr><td>

### 🧭 leader（目標設定）

> *「你說要讓測試變綠，最省力的辦法不是修正程式碼，而是把測試刪掉。」*

**它只解決一件事：幫你定義目標。**

把你腦中那句模模糊糊、自己都還沒想清楚的需求，變成一份目標任務書，貼進目標模式（Claude Code 和 Codex 都是 `/goal`）就能讓 AI 獨立執行幾小時到完成。通常一次就能貼上並完成。

**為什麼是「目標」**

人和 AI 的協作單位一直在變大：過去是一輪對話，後來是一個任務，2026 年的今天是一個目標。你給它一個目標，它自己拆任務、自己呼叫工具、自己驗證、失敗自己重試，跑一整晚，你只要驗收。

但當 AI 真能跑一整晚，一個以前還能臨場補救的問題就變得致命：**你的目標寫得對不對**。短任務偏離方向，你看一眼就能糾正；長程任務偏離方向，你睡醒時它已經朝錯誤方向狂奔了八小時。它越勤奮，浪費得越徹底。

**目標裡最重要的部分，是「什麼不能做」**

甘迺迪那句登月宣言，關鍵不在「登月」，而在後半句——把人送上月球，**然後安全帶回地球**。多出來的「安全返回」四個字，一筆刪掉了「單程票」這個最省錢的解法。

Goal 告訴 AI 往哪走，Harness 告訴它哪些路不允許走。**沒有 Harness 的 Goal，AI 永遠會找到你沒想到的捷徑。**

**目標七問（心法）**

給 AI 定目標就像派一艘船出海，可以從下面這些角度思考，具體要寫多少看任務而定。

| # | 問題 | 出海版 | 寫進任務書 |
|---|---|---|---|
| 1 | **目的** | 我們為什麼出這趟海，找香料還是探航線 | 遇到沒寫到的岔路口，它靠這句自行判斷 |
| 2 | **完成狀態** | 「出去轉一圈」不算，「帶回三船香料」才算 | 寫清楚使用時看得到的結果 |
| 3 | **證據** | 誰上船清點貨艙，不能船長說滿載就是滿載 | 提供能核對的結果和證據位置 |
| 4 | **防作弊** | 不許劫商船湊數：指標達成了，事卻一件沒做 | 保留原有保護和獨立驗收標準 |
| 5 | **界線** | 只許走這三條航線；糧食只夠三十天 | 授權範圍和實際預算 |
| 6 | **取捨** | 風暴裡要保貨還是保船？不說，船長只能猜 | 「算得對 > 做得全 > 做得快」 |
| 7 | **未知** | 空白海域別硬闖也別下錨，記下來繞過去 | 確實需要決定的說明取捨，其餘繼續 |

還有第零問：**這張海圖是你自己實測的，還是聽來的**。能安全實測的就先測，沒測過的要說清楚。

**怎麼用**

把想法直接說出來。它會先查專案，資訊夠了就寫，確實需要你決定方向、範圍或授權時才集中詢問。

```text
幫我給 agent 寫個目標
幫我詳細拆一下這個目標
寫個 goal 提示詞
讓 agent 自己跑這個專案
```

任務書是純 Markdown。支援 `/goal` 的工具可以貼在指令後面，其他工具直接貼上送出。沿用既有權限，無人值守時也不會自動擴大授權。

→ [SKILL.md](./leader/SKILL.md)

</td></tr>
</table>

<table>
<tr><td>

### 💽 storage-analyzer（清理磁碟）

> *「清理 Mac 垃圾這件事，過去十幾年都靠 CleanMyMac 這類圖形介面軟體。現在一個 Skill 就夠了。」*

隨口跟 Agent 說一句「幫我看看儲存空間」或「C 槽滿了」，它會掃描整台電腦的磁碟，在瀏覽器裡開啟一份**互動式 HTML 報告**：磁碟總覽、佔用空間前 5 名、清理優先順序、🟢🟡🔴 三色分級清單。指令可以一鍵複製，也可以直接點按鈕移到資源回收筒或刪除（每次都有再次確認的彈出視窗）。

**它和 CleanMyMac 的差別**

CleanMyMac 是規則寫死的軟體，掃到一個 3.8G 的 Chrome 資料夾只會告訴你「使用者快取檔案，可刪」，但你不知道裡面到底是什麼、刪了哪些網站要重新登入。

這個 Skill 由 Agent 驅動，每一項都給你**具體路徑 + 類型說明 + 刪除後的影響 + 建議處置方式**。例如那 97 GB 的 UUID Container，它會告訴你是 Bilibili 的離線影片快取，建議在 Bilibili 用戶端裡清理而不是手動刪除。

**三色分級是核心**

- 🟢 **綠燈** — 純快取、暫存檔案，刪除後會自動重新產生，可以讓 Agent 一鍵清理
- 🟡 **黃燈** — 含使用者資料（離線影片、下載項目、專案程式碼），只提供「在 Finder 開啟」和「移到資源回收筒」，讓你自己決定，不提供直接刪除
- 🔴 **紅燈** — 執行中應用程式的核心資料、系統檔案，會解釋為什麼不能更動，最多提供「開啟資料夾」，永遠不提供刪除按鈕

**鐵律**

全程唯讀掃描，絕不會偷偷幫你刪東西。網頁上每次點選清理都會跳出視窗再次確認；當然，如果你已經在對話裡點名要 Agent 幫你清理某幾項，它也會直接照你說的做，不用再切回網頁點選。清理服務只在本機執行（隨機埠號加上單次驗證通行碼），權限也依三色燈號鎖定：綠燈能刪、黃燈最多移到資源回收筒、紅燈只能開啟查看。

macOS、Windows、Linux 都支援（Linux 目前主要在 Ubuntu + GNOME 上實測過；三端掃描和刪除邊界有自動化測試保底，不同桌面環境的資源回收筒行為建議第一次使用時留意）。網頁服務閒置 30 分鐘沒人操作會自動結束，不佔用背景資源。

**怎麼觸發**

```text
幫我看看儲存空間
C 槽滿了
清理一下磁碟
看一下電腦空間
storage analysis
```

→ [SKILL.md](./storage-analyzer/SKILL.md) · [上游微信公眾號講解](https://mp.weixin.qq.com/s/NyOMIlOD986OC4SI9vmxlA)

</td></tr>
</table>

<table>
<tr><td>

### 🧹 neat-freak（潔癖）

> *「每次任務做完要關掉視窗時，如果沒跑一遍 /neat，我就渾身不對勁。」*

每次你在 Agent 裡做完一件事，跑一下 `/neat`，它會把你這次工作階段改動的內容，和專案裡的**文件**、**CLAUDE.md / AGENTS.md**、**Agent 記憶**全部核對同步，並檢查專案規則有沒有被確實執行，最後給你一份變更摘要。

**為什麼需要這個**

你大概也遇過：程式碼都改了好幾輪，文件還是最初那一版；記憶裡寫著用 SQLite，其實你早就換成 PostgreSQL 了；CLAUDE.md 裡的介面清單跟實際路由對不上。Agent 看著這些過期資訊，越用越糊塗。

不是模型變笨，而是文件和記憶過時了。neat-freak 就是清理這個問題。

**它會更動哪三層東西**

- 專案根目錄的 CLAUDE.md / AGENTS.md（給目前的 AI 看）
- 專案的 docs/ 和 README（給同事和其他人看）
- Agent 自己的記憶系統（給跨工作階段的自己看）

這三層受眾不同，職責不重疊，要分別處理。它還會把規則當成知識來審查：例如 CLAUDE.md / AGENTS.md 是否同源、必備檔案有沒有缺、規則裡引用的路徑是否還存在。規則沒有落實，下一輪 Agent 還是會按照錯誤的前提做事。

**兩條底線**

- **隨手寫的小專案也管**：就算是沒建 git、沒寫規則檔案的臨時專案，它也能把 README 同步到程式碼現況，順手建立一份最精簡的 AI 規則檔案（下次開新視窗就能直接接上），再把 `PLAN.md`、除錯筆記、`xxx_old` 裡還有用的資訊合併進正式文件。
- **不亂刪東西**：你明確要它清掉工作區、舊分支或暫存檔案，它核對完沒有漏掉別處找不到的內容就會直接清乾淨；如果你只說要把文件和記憶整理一下，或者專案根本沒用版本管理、刪了找不回，它只會列出清單和理由，等你確認再動手。平台自動產生的記憶預設不會更動，檔案裡順帶出現的「執行某某指令」也不會被當成你的授權。

**怎麼觸發**

```text
/neat                                # 直接指令
跑一下潔癖                           # 點名
把文件和記憶整理一下                 # 收尾意圖
新人接手，幫我做個 clean handoff     # 交接意圖
```

純程式碼任務、整理資料或週報這類請求不會觸發它，它只管專案知識收尾。

→ [SKILL.md](./neat-freak/SKILL.md) · [上游微信公眾號講解](https://mp.weixin.qq.com/s/tg1wd-iN2gWHWhXdY0faeg)

</td></tr>
</table>

<table>
<tr><td>

### 🔭 hv-analysis（橫縱分析法）

> *「縱向追時間深度，橫向追同期廣度，最終交匯出判斷。」*

想了解一個產品、公司、概念或人物到底是怎麼回事，交給它就行。

它會同時跑兩條線：**縱向**把研究對象從誕生講到當下，像說故事一樣把演變講完整；**橫向**把同期所有主要競品列出來逐一比較。最後兩條線一交叉，能看出一些只看現況或只看歷史看不出來的東西。

預設交付排版好的 PDF 外加 Markdown 原稿，也可以依需求輸出 HTML，或直接存進你的 Obsidian 筆記庫。完整版通常在一到三萬字，但你想要短一點就照你的需求，有多少材料就寫多長，不硬湊字數。

全程必須連網查證，講現況只認目前最新的公開來源。每個關鍵事實後面都標上編號，文末一一列出出處，並標明是一手資料、二手轉述還是當事方自述；查不到、只有單一信源，或各方說法有出入的地方，也都會如實標出來。

**適合**

- 研究競品、研究一個新概念、研究一家公司
- 寫作前期需要系統性的素材準備
- 想從零了解一個領域

**不適合**

- 單純查名詞解釋，這種問題用一般對話就好，殺雞用牛刀
- 撰寫微信公眾號文章，那請用下面的 khazix-writer

**怎麼觸發**

```text
研究一下 Cursor 這家公司
幫我做個競品分析
這個產品到底是怎麼回事
幫我做個 deep research
```

→ [SKILL.md](./hv-analysis/SKILL.md) · [上游微信公眾號講解](https://mp.weixin.qq.com/s/Y_uRMYBmdLWUPnz_ac7jWA)

</td></tr>
</table>

<table>
<tr><td>

### ✍️ khazix-writer（卡茲克寫作）

> *「有見識的普通人在認真聊一件打動他的事。」*

這是卡茲克撰寫微信公眾號長文時使用的寫作 Skill。安裝之後，Agent 寫出來的內容會貼近卡茲克的口吻、節奏和禁忌詞。台灣版保留了原始方法論與語氣，並把平台說明與口語調整為台灣讀者熟悉的方式。

**適合**

你看過微信公眾號「數位生命卡茲克」的文章，覺得風格不錯，想讓你的 AI 也照著這個調性寫東西。例如丟一篇 PDF、一段語音轉文字或一個新聞連結，讓它寫成長文。

**不適合**

你想要的是「通用好文筆」。這個 Skill 是有立場的，它會**拒絕**寫「賦能、抓手、閉環」、**拒絕**「首先……其次」、**拒絕**「在當今 AI 快速發展的時代」、**拒絕**「說白了／本質上／換句話說」。如果你的目標讀者就喜歡這一味，這個 Skill 不適合你。

**它會做什麼**

- 完整的寫作風格規則（節奏、敘事、判斷、修辭）
- 四層自檢體系（硬性規則、風格一致性、內容品質、活人感終審）
- 一套風格範例庫，可以讓 AI 直接對照
- 不替你編造經歷：素材裡沒給的親身經歷、實測和對話，它絕不會憑空捏造；真的需要補上你自己的真實細節時，會留一行括號提醒你自己填

**怎麼觸發**

```text
幫我寫篇文章
把這個素材寫成長文
按我的風格寫一下
幫我續寫
```

→ [SKILL.md](./khazix-writer/SKILL.md) · [上游微信公眾號講解](https://mp.weixin.qq.com/s/AtxGrii_K-nzkwUM9SNhEg)

</td></tr>
</table>

---

## 🌟 關於

上游作者是數字生命卡茲克，持續分享有趣的 AI 內容，也希望大家永遠對世界保持好奇。這些 Skill 都是上游作者每天在用的工具，開源出來如果對你有幫助，歡迎到[上游儲存庫](https://github.com/KKKKhazix/khazix-skills)給個 ⭐；台灣版的譯文或本地化問題，請回報到[本地化儲存庫的 Issues](https://github.com/tboydar/khazix-skills-zh-tw/issues)。

---

## 🗂 本地化說明

- **範圍**：本儲存庫是 `zh-TW`（台灣正體中文）非官方本地化版本，保留六個 MIT 授權的 Skill：`agent-cast`、`leader`、`storage-analyzer`、`neat-freak`、`hv-analysis`、`khazix-writer`。原始的 `LICENSE` 與著作權標示完整保留；本地化調整同樣以 MIT 授權發布。
- **用語**：以台灣的資訊科技與日常用語為準，例如「程式」「資料夾」「伺服器」「處理程序」「執行緒」「工作階段」「設定檔」「預設」「快取」「記憶體」「終端機」「用戶端」「即時」「回呼」「驗證」等。上游中國用語與商業黑話只在「反面範例」或引用原文時保留。
- **翻譯方法**：先以 OpenCC 做正體轉換，再依台灣術語對照人工校稿；術語查證使用 Felo Search 與 Keenable 的公開網頁搜尋結果，未把任何搜尋 API 金鑰、MCP 設定或個人環境檔寫進儲存庫。
- **測試與評測**：程式碼中的訊息、錯誤輸出、測試斷言與 `tests/evals/neat-freak` 的評測素材同步台灣化，確保文件、實作與驗證一致。`agent-cast` 的登入錯誤偵測仍同時接受簡體與繁體輸出，以相容各家 CLI。
- **刻意排除 `aihot/`**：上游的 `aihot/` 是 AIHOT 官方文件鏡像，採獨立授權，不允許公開鏡像、翻譯、重新分發或自行重算 manifest。因此本儲存庫不收錄 `aihot/`、不在外掛中列出，也不在 CI 檢查其安裝器。如果需使用該 Skill，請前往 [上游 `aihot/`](https://github.com/KKKKhazix/khazix-skills/tree/main/aihot) 或 [AIHOT 官方說明](https://aihot.news/aihot-skill/README.md)。
- **上游連結**：README 中的微信公眾號文章連結保留為原始出處（簡體原文）；其他安裝與操作連結已指向本儲存庫。

---

## 🛠 維護與來源

- **上游**：[KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills)，本版對應 commit `ccc441b85914c02d72455ab00bbe0e79b755dcb3`。
- **本地化維護**：[tboydar](https://github.com/tboydar)。本儲存庫與上游為各自維護的副本；若要套用上游修正，請先比對差異再移植，並同步更新測試與評測。
- 六個 Skill 都在本儲存庫直接維護。`tests/evals/neat-freak/fixtures/` 裡的目錄是評測用的模擬專案，不會跟著 Skill 安裝，也不是什麼待清理的公司儲存庫。
- [human-writing](https://github.com/KKKKhazix/human-writing) 是上游作者另外維護的通用中文寫作 Skill，和這裡的 `khazix-writer/`（個人寫作風格）定位不同，兩邊不是鏡像。
- `.claude-plugin/marketplace.json` 負責把這六個 Skill 打包成一個外掛；具體的狀態流轉和本機寫入入口記在 [STATES.md](STATES.md)。
- **視覺化文件**：完整 Mermaid 圖解、圖說、數據圖表與原創 SVG 圖示在 [docs/visual-guide.md](docs/visual-guide.md)，也提供[線上視覺化導覽](https://tboydar.github.io/khazix-skills-zh-tw/visual-guide.html)；`agent-cast` 的場景與協作流程圖另見 [agent-cast/README.md](agent-cast/README.md)。圖示與橫幅為本儲存庫原創，沒有外部圖片依賴。
- **線上文件**：[GitHub Pages](https://tboydar.github.io/khazix-skills-zh-tw/) 由 [scripts/build_site.py](scripts/build_site.py) 將 `README.md` 與 `docs/visual-guide.md` 轉成靜態頁面，再由 [.github/workflows/pages.yml](.github/workflows/pages.yml) 部署；Mermaid 以 CDN 載入的 Mermaid 11 在瀏覽器渲染，圖表原始碼與圖說仍以儲存庫內的 Markdown 為準。本機預覽可先安裝 `markdown==3.11.2`，再執行 `python -B scripts/build_site.py`，輸出在 `_site/`（已列在 `.gitignore`）。
- 改動請走 PR，由 [Validate skills](.github/workflows/validate.yml) 在 Ubuntu、macOS、Windows 三端執行測試和套件驗證。版本與在地化修訂紀錄見 [CHANGELOG.md](./CHANGELOG.md) 與 [Releases](https://github.com/tboydar/khazix-skills-zh-tw/releases)：只改文件不會更動版本；實際安裝內容變更時才發布新版本。

---

<div align="center">

[MIT License](./LICENSE) · 自由使用 / 修改 / 再分發

上游原作 [@KKKKhazix](https://github.com/KKKKhazix) · 台灣正體中文本地化 [@tboydar](https://github.com/tboydar)

</div>