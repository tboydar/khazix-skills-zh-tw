# Linux 資料佈局與分級參考

分析 Linux 掃描結果時讀這份。說明「東西存在哪、怎麼辨認、歸哪一級」。

> **適用範圍**：路徑與分級依據 XDG/FHS，各發行版通用；但清理指令範例以 **Debian/Ubuntu 系** 為主（本 skill 僅在 Ubuntu 26.04 實測），文中已標註 Fedora/Arch 的對應寫法。`~/snap`、`/var/lib/snapd` 僅 snap 使用者存在；無 snap 的發行版自動跳過。

## 關鍵目錄

| 目錄 | 裝什麼 | 典型分級 |
|---|---|---|
| `~/.cache/*` | 應用/工具快取（pip、uv、huggingface、瀏覽器） | 🟢 可自動清理 |
| `~/.npm`、`~/.cargo`、`~/.rustup`、`~/.gradle`、`~/.m2`、`~/go/pkg` | 開發快取/工具鏈 | 🟢 |
| `~/.local/share/Trash` | 資源回收筒內容（已刪除待清空） | 🟢 清空資源回收筒（需確認） |
| `~/.local/share/*` | 應用資料（flatpak、podman、pnpm、聊天記錄） | 🟡 多為使用者資料 |
| `~/snap/*` | snap 應用使用者資料（含快取子目錄 `~/snap/*/current/.cache`） | 🟡 使用者資料，快取子路徑可 🟢 |
| `~/Downloads` 裡的 .deb/.iso/.tar.gz | 安裝檔／映像檔殘留 | 🟢（確認不用後） |
| `/var/cache/apt` | apt 套件快取（**Debian/Ubuntu**；Fedora 為 `/var/cache/dnf`，Arch 為 `/var/cache/pacman`） | 🟢（Debian/Ubuntu：`sudo apt clean`；Fedora：`sudo dnf clean all`；Arch：`sudo pacman -Sc`，均需 root） |
| `/var/log` | 系統日誌 | 🟢 部分可清（`journalctl --vacuum-size`，需 root），一般歸藍色 |
| `/var/lib/snapd/snaps` | snap 舊版本 .snap 檔案（**僅裝了 snap 的發行版，常見於 Ubuntu**） | 🟢 但需 root（只給指令，不代跑） |
| `/var/lib/docker`、`/var/lib/containers` | 容器映像檔／資料卷 | 🟡 映像檔用 `docker system df` 檢視；資料卷可能含資料 |
| `/opt`、`/usr/local` | 手動安裝的軟體 | 🔴 想解除安裝時標燈，提供間接釋放的步驟 |
| `/tmp` | 暫存檔（重新開機可清除） | 🟢（注意可能有執行中的程式依賴） |
| 系統檔案、apt 套件來源快取 | 系統 | 不標燈號，歸類為藍色「系統及其他」 |

## 辨認"神秘大目錄"

- `du` 出來的隱藏目錄（`.local`、`.cache` 下 UUID/雜湊命名）：`ls` 進一層看內容，按檔案類型判斷（`.whl`/`.tar` 是快取，`*.db`/`*.json` 是應用資料）
- `~/go/pkg/mod`、`~/.cargo/registry` 是模組快取，刪除後下次會重新下載，🟢
- `node_modules` 散見各專案：屬於專案程式碼的一部分，歸 🟡（專案不再使用時才刪），不列入 🟢
- 仍維持唯讀，不要更動檔案

## 掃描與磁碟計算方式

- 掃描不跳過掛載點：ZFS 資料集、btrfs 子磁碟區掛在 `/var/lib`、`/home` 等處，但用的是同一個儲存池或同一顆磁碟。家目錄或 `/var` 下若掛了網路磁碟、外接硬碟，容量也會算進去，判斷前用 `findmnt -T <路徑>` 看它屬於哪個檔案系統。
- 磁碟總覽按 ZFS 池或裝置合併：系統磁碟是掛載 `/` 的那顆，其他儲存池和磁碟列在「其他磁碟」。ZFS 的已用是各資料集自身資料之和，不含快照；快照用量看 `zfs list -t snapshot`（只提供指令，不代為刪除）。
- 🔴 項在 Linux 上不提供 `app_paths`（開啟按鈕只允許家目錄內），解除安裝寫成套件管理員指令：`sudo apt remove <包>`、`sudo snap remove <名>`、`flatpak uninstall <id>`。

## 權限注意

- 一般使用者無法讀取 `/var/lib/docker`、`/root` 等：du 輸出為空 → 掃描會默默跳過。在報告的 `denied` 裡列出來，提示「這部分容量未計入」
- 需要 root 的清理指令（apt clean、journal vacuum）只寫進報告的指令區讓使用者自行執行，**絕不代為執行 sudo**

## 間接釋放（寫進 long_term，不標紅燈）

- Debian/Ubuntu：`sudo apt autoremove && sudo apt clean`；Fedora：`sudo dnf autoremove && sudo dnf clean all`；Arch：`sudo pacman -Sc && pacman -Qtdq | sudo pacman -Rns -`
- `journalctl --vacuum-size=200M`（通用，需 root）
- snap 舊版本（僅 Ubuntu 等裝了 snap 的系統）：`sudo snap list --all | grep disabled` 後 `sudo snap remove <rev>`
- 重新開機可清除 `/tmp`、釋放部分快取頁
- 大檔案歸檔到外接磁碟／NAS／雲端硬碟

## 刪除機制

`server.py` 在 Linux 用 `gio trash`（GIO／GLib，GNOME 內建、KDE 通常也會安裝，移入 `~/.local/share/Trash`，可還原；目標與 Trash 不同檔案系統時落在 `$topdir/.Trash-$uid`）；無 gio 時退回 `trash`（trash-cli，最小環境可 `apt install trash-cli` 後使用）；兩者都沒有則該按鈕會顯示錯誤（「直接刪除」不受影響）。開啟資料夾用 `xdg-open`（freedesktop 標準，各桌面發行版通用）。

**符號連結佈局**：不少發行版／使用者把 `~/.cache`、`~/.cargo`、`~/.npm`、`~/.rustup` 等做成指向集中快取目錄（如 `~/.dev-cache/*`）的符號連結。清理這類目標時給卡片加 `clear_contents: true`（只清除內容、保留目錄），否則整目錄刪除會讓連結懸空。
