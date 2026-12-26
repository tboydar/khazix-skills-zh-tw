# macOS 資料佈局與分級參考

分析 macOS 掃描結果時讀這份。說明「東西存在哪、怎麼辨認、歸哪一級」。

## 關鍵目錄

| 目錄 | 裝什麼 | 典型分級 |
|---|---|---|
| `~/Library/Caches/*` | 應用/工具快取（瀏覽器、Homebrew、pip、playwright） | 🟢 可自動清理 |
| `~/.cache/*`、`~/.npm`、`~/.cargo`、`~/.gradle`、`~/.m2` | 開發快取 | 🟢 |
| `~/Library/Developer/Xcode/DerivedData`、`CoreSimulator` | Xcode 建置／模擬器 | 🟢 |
| `~/Library/Containers/<UUID 或 bundleid>` | 沙盒應用資料（聊天記錄、離線影片、設定） | 🟡 多為使用者資料 |
| `~/Library/Application Support/*` | 應用資料（Chrome Profile、Claude VM、飛書） | 🟡 |
| `~/Downloads` 裡的 .dmg/.pkg | 安裝檔殘留 | 🟢 |
| `/Applications/*.app` | 應用程式本體 | 🔴 僅在重複安裝或想解除安裝時標燈，否則歸類為藍色 |
| 系統檔案、APFS 本機快照 | 系統 | 不標燈號，歸類為藍色「系統及其他」 |

## 辨認"神秘 UUID 容器"

`~/Library/Containers/` 下 UUID 命名的大目錄，要查清屬於哪個 App：
- `ls` 進 `Data/Documents/`、`Data/Library/`，找帶 bundle id 的子目錄（如 `com.bilibili.bbad` → Bilibili）
- 佔用空間的大戶常藏在隱藏目錄（如 `.Downloads/` 裡的 `.bilitask` 離線影片）
- 仍維持唯讀，不要更動檔案

## 間接釋放（寫進 long_term，不上紅燈）

- 系統"可清除空間"磁碟緊張時自動回收
- 重新開機可釋放部分置換空間（swap）／暫存快照
- `brew cleanup --prune=all`、清 Xcode DerivedData
- 調整 Time Machine 本機快照保留策略

## 刪除機制

`server.py` 在 macOS 透過 osascript 呼叫 Finder 將項目移到垃圾桶；首次會跳出自動化授權提示，點選允許即可。
