# agent-cast

<img src="../docs/assets/icons/agent-cast.svg" width="72" height="72" alt="agent-cast 圖示">

讓你目前使用的 AI 程式設計助手，隨時呼叫電腦上安裝的其他 AI 一起合作：各自獨立提出方案、幫忙挑毛病、接手一塊工作去寫，或是在改完程式碼後幫忙審查一遍。

更多跨 Skill 的流程圖與圖說，請見 [視覺化圖解](../docs/visual-guide.md)。

你只要像平常一樣開口就好。要找誰、怎麼交辦、結果回來後怎麼核對，主助手都會自行處理。

前提很簡單：想請來幫忙的 AI 工具，得先在電腦上安裝好它的命令列版本並完成登入（只有網頁版的不行）。

## 平常怎麼用

直接用日常說話的方式提需求即可：

- **「這個方案也讓 Gemini 獨立提一份」** — 它不會看目前的方案，各自提出想法；主助手核對後再整合成一份給你。
- **「讓 GPT 看看我的方案」** — 幫忙找出漏洞和風險，並說說換成它會怎麼做。
- **「這部分交給 Codex 來做」** — 給它一份乾淨的獨立副本去執行，不會碰到你目前的檔案，驗收沒問題再合併進來。
- **「讓 GPT 審一下剛才的改動」** — 自動帶上尚未提交的改動，依嚴重程度列出問題，主助手回到程式碼核對後再處理。
- **「問問 Gemini 怎麼看」** — 卡關或拿不定主意時，順口聽聽另一個模型的意見。
- **「讓 GPT 和 Gemini 都看看我的方案」** — 兩個模型同時獨立查看、互不干擾，主助手對照核對後一起回報。

無論你主要使用的是 Claude Code、Codex 還是 Antigravity，電腦上安裝的其他工具都能隨時叫來幫忙。中國廠商的工具（Kimi Code、通義千問、DeepSeek Harness、ZCode、MiniMax、CodeBuddy）和開源工具（OpenCode、Hermes、OpenClaw、pi）也一樣支援。即使電腦上只安裝了一個工具，它也會另外開啟一段全新對話，換個角度再查一次。

## 安裝

直接對你目前使用的 AI 助手說這句話即可（如果打不開連結，也可以到 [Releases](https://github.com/tboydar/khazix-skills-zh-tw/releases) 下載 `agent-cast` 獨立套件交給它）：

```text
幫我安裝這個 skill：https://github.com/tboydar/khazix-skills-zh-tw/tree/main/agent-cast
```

如果你想同時在多個工具裡使用，建議放在 `~/.agents/skills/agent-cast`，再用符號連結掛給其他工具，以後只要更新一份，設定本身也是共用的：

```bash
git clone --depth 1 https://github.com/tboydar/khazix-skills-zh-tw.git /tmp/khazix-skills-zh-tw \
  && mkdir -p ~/.agents/skills \
  && cp -R /tmp/khazix-skills-zh-tw/agent-cast ~/.agents/skills/agent-cast \
  && rm -rf /tmp/khazix-skills-zh-tw

# Claude Code
mkdir -p ~/.claude/skills && ln -sfn ~/.agents/skills/agent-cast ~/.claude/skills/agent-cast

# Antigravity（如果尚未在 skills.json 裡指向 ~/.agents/skills）
mkdir -p ~/.gemini/config/skills && ln -sfn ~/.agents/skills/agent-cast ~/.gemini/config/skills/agent-cast
```

安裝好後，如果目前的對話還沒辨識到，開一段新對話再試即可。

第一次使用時，腳本會自動花不到 1 秒掃描電腦上安裝了哪些工具，不用手動填路徑，也不用事先逐一測試，要用誰直接叫就好。如果某個工具還沒登入，照提示登入一次再試即可。

## 改設定、自訂場景和延伸開發

安裝完不是固定不變的，怎麼順手就怎麼調整：

**1. 隨時修改預設設定和模型**

直接跟助手說就能改。平常沒指定時，各工具會使用自己的預設模型，廠商推出新一代模型時也不用跟著調整：

- 「看看現在預設是怎麼安排的」
- 「以後審改動預設找 Gemini」
- 「提方案時讓 Gemini 用最強的模型，想仔細一點」
- 「這次讓 GPT 用最強的模型看一下」（只影響這一次，不改預設）
- 「看看 Gemini 有哪些模型可以選」
- 「幫我重設 agent-cast 的設定」

**2. 自訂你自己的場景**

內建五種場景：提方案、看方案、交辦工作、審改動、隨便問。你也可以在 `~/.config/agent-cast/scenes/` 放一個自己的 Markdown 檔案，例如新增「審文案」或「查安全」的專屬場景，以後升級 skill 也不會被覆蓋。

**3. 串接自己的 Agent 或延伸開發**

如果你有自己寫的 Agent、不在內建清單裡的命令列工具，或是想把 Claude Code / OpenCode 接到中國模型和其他介面，只要說一聲「我安裝了某某，幫我接進來」，或直接照 [references/extend.md](references/extend.md) 的說明擴充即可。

## 支援哪些工具

只需要 Python 3.9+，沒有任何第三方套件依賴。設定和自訂場景放在 `~/.config/agent-cast/`，裡面不會儲存金鑰。

內建 15 個工具的自動辨識（2026 年 12 月於 macOS 實測通過，登記在 `agents.json`）：

- **直接呼叫命令列**：Codex、Claude Code、Antigravity、智譜 ZCode（需先安裝好桌面應用程式）、OpenClaw（每次另開新的一輪，不支援續聊）
- **透過 ACP 協定串接**（內建輕量用戶端）：Gemini CLI、Grok Build（原 Cursor）、OpenCode、Hermes Agent、pi（需另裝 `pi-acp`）、DeepSeek Harness、CodeBuddy、Qwen Code、Kimi Code、MiniMax Code

目前已在 macOS 上完整實測全部 15 個工具；Windows 與 Linux 也做了跨平台調校，並通過三個平台的自動化測試（Windows 11 實機驗證過掃描、啟動與逾時清理；各工具在真實帳號下的呼叫結果歡迎回報。Windows 若沒有 `python3`，助手會自動改用 `python` 或 `py -3`）。

## 圖解

### 圖 A1｜五種場景怎麼選

```mermaid
flowchart LR
    Q{"想請其他模型<br/>做什麼？"}
    Q -->|"還沒想到做法"| P["📋 plan<br/>提方案<br/>各自獨立提出，<br/>不偷看目前方案"]
    Q -->|"方案已寫好，<br/>想先找漏洞"| C["🔍 check<br/>看方案<br/>唯讀、最多<br/>兩輪，<br/>列出事實出入<br/>與風險"]
    Q -->|"有可獨立交辦的工作"| W["🛠 work<br/>交辦工作<br/>在乾淨的<br/>獨立副本寫入，<br/>驗收後再合併"]
    Q -->|"剛改完，<br/>想先審再交出去"| R["🧪 review<br/>審改動<br/>帶入未提交改動<br/>與新檔，<br/>只看不改"]
    Q -->|"卡關、報錯<br/>或想聽意見"| A["💬 ask<br/>隨便問<br/>開放式問答，<br/>不預設執行"]
    P --> N["🤖 主助手回到<br/>程式碼核對<br/>後定案"]
    C --> N
    W --> N
    R --> N
    A --> N
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
    classDef scene fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef host fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E;
    class Q decision;
    class P,C,W,R,A scene;
    class N host;
```

**圖說**：五種場景的差別在於能不能寫入、是否自動帶入未提交改動，以及預設限制幾輪。無論哪一種，對方回傳的內容都只是線索，主助手會回到程式碼核對後才定案；`work` 的改動則要等主助手驗收通過才合併與提交。

### 圖 A2｜一次多模型協作的流程

```mermaid
sequenceDiagram
    autonumber
    actor U as 👤 你
    participant M as 🤖 主助手
    participant C as 🐍 agent-cast
    participant O as 🧠 其他 AI 工具
    U->>M: 讓 Gemini 也看看我的方案
    M->>C: 指定場景、對象目錄與任務
    C->>O: 送出任務與場景提示詞
    O-->>C: 回傳方案、風險或改動結果
    C-->>M: 附上回答與工作階段資訊
    M->>M: 回到程式碼與目錄逐條核對
    M-->>U: 說明哪些採用、哪些不採用與理由
    Note over C,O: 子助手不再往下轉派；唯讀場景靠提示詞與前後目錄快照核對，不是系統層硬隔離。
```

**圖說**：你只需要用日常說話的方式提出需求，主助手會挑選場景、呼叫已安裝且已登入的工具，並在結果回來後逐條核對。若只是請對方看方案或審查，主助手會先回報核對結論與建議，不會擅自修改檔案。

## 機制與限制（技術說明）

- **主助手負責核對和定案**：另一個模型回傳的結論都只當作線索，主助手會對照真實程式碼核對後再採納。
- **唯讀約束靠提示詞 + 事後比對**：呼叫時依工具平常的執行方式啟動，在任務最前面寫明只看不改、不提交、不再轉派，並在結束後比對目錄有沒有檔案變動。這不是系統層級的強制隔離，**不要拿來審查來歷不明的外部程式碼或陌生儲存庫**。
- **交辦前檢查乾淨目錄**：目前工作區有尚未提交的改動時會先攔下，由主助手準備獨立的乾淨副本交給對方，改完驗收後再合併。
- **避免空轉與遞迴**：被派出的子助手禁止再往下轉派；自動略過目前正在使用的主助手；審改動會自動附上尚未提交的變更和新增檔案；看方案與審改動預設最多兩輪；某個工具失敗後會短時間冷卻，避免反覆失敗。
- **設定裡不存金鑰**：需要另外設定介面金鑰或長期憑證時，寫在自己保管的環境檔案裡，設定只記錄檔案路徑。

不想用了，直接讓助手刪除這個 skill 目錄即可；想連設定一起清乾淨，順便刪掉 `~/.config/agent-cast/`。

## 授權

本專案採用 [MIT 授權](../LICENSE) 開源。玩得開心！