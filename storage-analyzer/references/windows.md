# Windows 資料佈局與分級參考

分析 Windows 掃描結果時讀這份。說明「東西存在哪、怎麼辨認、歸哪一級」。
注意：下面的路徑是常見位置，不同版本和安裝方式會有出入，分析時先確認路徑在這台機器上真實存在。

## 多磁碟機代號

Windows 通常有多顆磁碟（C:、D:…）。磁碟總覽會列出所有磁碟，但**分析和清理聚焦系統磁碟 C:**——快取、AppData、暫存檔幾乎都在 C:。其他磁碟（D: 等）一般是使用者自行存放的資料／遊戲，歸 🟡 讓使用者自己判斷，不要自動提供刪除按鈕。

## 關鍵目錄

| 目錄（環境變數） | 裝什麼 | 典型分級 |
|---|---|---|
| `%LOCALAPPDATA%`（`C:\Users\<u>\AppData\Local`） | 瀏覽器快取、應用資料、Temp，最大頭 | 快取 🟢 / 應用資料 🟡 |
| `%LOCALAPPDATA%\Temp`、`%TEMP%` | 暫存檔 | 🟢 |
| `%APPDATA%`（Roaming） | 應用設定/資料 | 🟡 |
| 瀏覽器快取 `%LOCALAPPDATA%\Google\Chrome\User Data\*\Cache`、Edge 同構 | 瀏覽器快取 | 🟢 |
| 瀏覽器 `User Data\<Profile>`（非 Cache 部分） | 書籤/登入狀態 | 🟡 |
| `%USERPROFILE%\.cache`、`.npm`、`.gradle`、`.m2`、`.nuget\packages`、`%LOCALAPPDATA%\pip\Cache`、`Yarn` | 開發快取 | 🟢 |
| `C:\Program Files`、`Program Files (x86)` | 應用程式本體 | 🔴 僅在重複安裝或想解除安裝時標燈，否則歸類為藍色 |
| `%USERPROFILE%\Downloads` 的安裝檔 | exe／msi 殘留 | 🟢 |
| `C:\$Recycle.Bin` | 回收站 | 🟡 提示使用者清空 |

## 系統佔用（不標燈號，歸類為藍色「系統及其他」，間接釋放寫進 long_term）

- `C:\Windows\WinSxS`：元件儲存，**絕不能手動刪除**，用 `DISM /Online /Cleanup-Image /StartComponentCleanup`
- `C:\Windows\SoftwareDistribution\Download`：Windows Update 快取，用磁碟清理工具處理
- `hiberfil.sys`（休眠）、`pagefile.sys`（虛擬記憶體）：系統管理，別手動刪
- 間接釋放：設定 > 系統 > 儲存 > 儲存感知；`cleanmgr`（磁碟清理）；點選「清理系統檔案」後勾選 Windows 更新清理

## 刪除機制

`server.py` 在 Windows 用 ctypes 調 `SHFileOperationW`(FOF_ALLOWUNDO) 移入資源回收筒；純標準函式庫。🟢 項的 `trash_paths` 應在使用者設定檔（`%USERPROFILE%`）目錄內，便於白名單與 HOME 越界驗證通過。

## 目錄連結與專案

先用 `Get-Item -Force` 檢查 LinkType、Target，junction 不計入實體大小；`.git` 檔案也是 worktree 的識別方式。專案和工具安裝目錄不能僅憑體積大、時間久就列入可清理項。UTF-8 輸出在 PowerShell 用 `Out-File -Encoding utf8` 儲存。
