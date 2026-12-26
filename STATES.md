# 安裝與清理狀態

## 磁碟清理

`storage-analyzer/scripts/scan.py` 產生磁碟事實，分析結果 JSON 給出候選路徑；靜態 HTML 沒有操作權限。只有本機 `server.py` 加入本輪 token、路徑白名單和 `/action` 後，頁面才能請求開啟、移到資源回收筒或刪除。

一次清理由頁面按鈕、`data-paths` 中尚未處理的路徑、`.cleaned` 樣式，以及伺服器回應 `ok/error/done` 共同表達：待確認 → 處理中 → 完成／部分完成／結果未確認。`report_template.html` 的 `postAction` 管理請求中的按鈕；`doDelete/doBatch` 更新剩餘路徑和完成標記；`server.py:Handler.do_POST` 先驗證整批，再依序呼叫作業系統，每完成一項才加入 `done`。

請求執行時會停用同一組的整組和單項按鈕，避免批次清理尚未結束就從單項入口重複處理相同路徑；收到結果後恢復未完成項的按鈕。

部分失敗必須保留 `done`：已完成的路徑從後續請求移除，完成的項目移除刪除按鈕，未完成的項目仍可在再次確認後處理。不能只看 `ok=false` 就把全部路徑都當成沒處理過；快取可能已重新產生，再次全部刪除會處理到使用者上次操作後產生的資料。單項含多個路徑和整組操作使用相同的剩餘路徑計算。網路斷線而未收到 `done` 時顯示連線失敗，不宣稱已刪除；重新掃描才能確認磁碟事實。處理程序重啟不會從舊頁面自動續刪。

`35bd05b`（#74）的批次驗證、工作樹保護與已不存在路徑處理保留；#80 重現並修正了「第一條成功、第二條失敗，重試仍提交第一條」的頁面錯誤，沒有證據顯示它曾造成實際誤刪。

### 圖 S1｜一次清理請求的狀態流轉

```mermaid
stateDiagram-v2
    state "待確認" as Pending
    state "處理中" as Running
    state "完成" as Done
    state "部分完成" as Partial
    state "結果未確認" as Unknown
    [*] --> Pending
    Pending --> Running: 使用者確認，<br/>請求通過整批驗證
    Running --> Done: 全部項目完成<br/>並收到 done
    Running --> Partial: 伺服器回報失敗，<br/>保留已完成項目
    Running --> Unknown: 網路斷線<br/>或未收到 done
    Partial --> Running: 再次確認後<br/>只送未完成項目
    Unknown --> Pending: 重新掃描<br/>確認磁碟事實
    Done --> [*]
```

**圖說**：只有本機 `server.py` 能讓頁面請求操作；靜態 HTML 停在唯讀報告，不進入這張狀態圖。整批驗證未通過時不會呼叫任何檔案操作，頁面恢復按鈕並保留全部剩餘路徑。只要部分項目成功，`done` 就必須保留，已完成項目從後續請求移除，未完成項目可再次確認後重試；處理程序重啟不會從舊頁面自動續刪，未收到 `done` 時也不宣稱已刪除。

## agent-cast 本機設定與執行狀態

`agent-cast/cast.py` 在使用者層級目錄 `~/.config/agent-cast/`（可用 `AGENT_CAST_CONFIG` 覆寫）讀寫兩份狀態檔：`config.json` 儲存本機掃描到的成員啟動指令、試用／使用結果與場景偏好（不存金鑰，金鑰只透過使用者自行管理的 `--env-file` 路徑引用）；`state.json` 儲存工作階段輪數與失敗冷卻時間。兩者統一透過 `.cast.lock` 檔案鎖加暫存檔原子置換寫入，避免多路並行呼叫互相覆蓋。被派出的子處理程序會帶 `AGENT_CAST_ACTIVE=1` 防止遞迴巢狀；唯讀場景透過前後目錄快照核對檔案是否被更動，但不提供系統層級的硬隔離。

### 圖 S2｜設定與狀態的原子寫入

```mermaid
sequenceDiagram
    autonumber
    participant C as 🐍 cast.py
    participant L as 🔒 .cast.lock
    participant D as ⚙️ 本機設定與狀態
    participant T as 📝 暫存檔
    participant S as 🤖 子處理程序
    C->>L: 取得檔案鎖
    C->>D: 讀取 config.json 或 state.json
    D-->>C: 成員設定、試用結果、輪數與冷卻資料
    C->>T: 寫入更新後的內容
    C->>D: 以暫存檔原子置換正式檔
    C->>L: 釋放檔案鎖
    C->>S: 啟動工具並帶 AGENT_CAST_ACTIVE=1
    S-->>C: 回傳結果；子程序不可再往下轉派
    Note over C,D: config.json 不存金鑰，只記 --env-file 路徑；唯讀場景另以前後目錄快照核對
```

**圖說**：多路並行呼叫共用 `.cast.lock`，修改期間先寫暫存檔再原子置換，避免 `config.json` 與 `state.json` 互相覆蓋。子處理程序帶著 `AGENT_CAST_ACTIVE=1` 執行，不會再往下轉派；唯讀場景的目錄快照核對只是事後檢查，不是系統層級的硬隔離。

## 沒有持久業務狀態的部分

`leader`、`khazix-writer`、`neat-freak`、`hv-analysis` 的主體是指令和單次驗證／產生程式；`tests/evals/neat-freak/fixtures` 是模擬的評測專案。它們沒有背景工作、資料庫或持久業務狀態，不把流程文字或測試變數誤算為執行狀態。上游另一個儲存庫 `human-writing` 同樣是靜態 Skill 與文字驗證工具，不受本儲存庫狀態影響。