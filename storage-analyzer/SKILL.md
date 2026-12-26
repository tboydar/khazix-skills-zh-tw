---
name: storage-analyzer
description: >
  macOS / Windows / Linux 唯讀儲存空間分析助手（自動識別系統）。掃描整台電腦的磁碟用量，找出
  佔空間大戶，把每一項分成 🟢可自動清理 / 🟡需人工判斷 / 🔴謹慎清理 三級並給出
  可執行的處置方案，產生排版精美、可摺疊、指令可一鍵複製的互動式 HTML 報告，並可
  在本機啟動服務，在網頁上一鍵清理（移到垃圾桶／直接刪除）。掃描全程唯讀。務必在以下場景
  使用：使用者說"儲存分析""磁碟滿了""C盤/硬碟滿了""空間不夠""清理空間"
  "清理磁碟""佔空間""哪些東西佔地方""幫我看看儲存""看一下電腦儲存/空間"
  "儲存空間""電腦空間不夠""記憶體滿了/不夠/不足""看下記憶體/儲存"（中文口語裡
  "記憶體"常指儲存空間）"storage analysis""disk cleanup""清快取""磁碟清理"；
  或使用者抱怨電腦沒空間、想知道是什麼佔用磁碟、想要清理建議時。注意：若使用者明確
  指執行記憶體/RAM（如「哪個處理程序佔用記憶體」「記憶體佔用太高」想看活動監視器），那是 RAM
  不是儲存，不屬於本 skill。
---

# Storage Analyzer

對 macOS / Windows / Linux 做一次唯讀儲存空間分析，產出互動式 HTML 報告。流程：掃描 → 分析分級 → 產生網頁 → 開啟。

## 鐵律

- **全程唯讀。** 只能執行掃描、統計、列出目錄、讀取中繼資料（df、du、diskutil、stat、ls）。掃描階段不執行刪除、移動、清空資源回收筒或修改權限。
- **清理必須有明確授權。** 只請求分析不等於授權刪除；使用者已批准具體項目時，Agent 可在相同權限邊界內代為操作，不必要求使用者再點一次瀏覽器。網頁按鈕保留逐次確認。
- **估算標註清楚。** 涉及"可釋放空間"一律說明是估算值。
- **路徑、指令保留原文不翻譯。**

## 執行流程

### Step 1 掃描（唯讀）

從宿主當前載入的 Skill 位置取得實際絕對目錄並設為 `STORAGE_SKILL_DIR`；每個新 shell 都要重新賦值。輸出寫入目前任務的工作目錄，腳本使用帶引號的絕對路徑：

```bash
python3 "$STORAGE_SKILL_DIR/scripts/scan.py" > storage_scan.json
```

`scan.py` 自動識別系統（`sys.platform`）：
- **macOS**：掃 home、library、caches、containers、group_containers、app_support、applications、downloads、dev_caches，用 `du -x` 算大小（不跨卷）。掛載點會被跳過並寫進 `warnings`，例如 Xcode 的 `~/Library/Developer/CoreDevice/DeviceFS`：它是模擬器/裝置檔案系統的虛擬掛載，顯示幾十 GB 但不佔這顆磁碟的空間，不要列為清理項目。再次深入檢視時同樣用 `du -x`。
- **Windows**：掃 user_profile、appdata_local、appdata_roaming、temp、downloads、program_files(_x86)、dev_caches，用 `os.scandir` 算大小；`system.disks` 含所有磁碟機代號。
- **Linux**：掃 home、`.cache`、`.local/share`、downloads、`/var`、`/tmp`、dev_caches（pip/uv/cargo/npm/go/docker/snap 等），用 `du` 算大小，不跳過掛載點（ZFS 資料集、btrfs 子磁碟區和這顆磁碟位於同一個儲存池）；`system.disks` 來自 GNU `df`，按 ZFS 池或裝置合併，主磁碟是掛載 `/` 的那顆（解析失敗時退回根分割區資訊）。

輸出 JSON：`system`（系統/磁碟資訊，含 `disk_name` 主盤名 + `disks` 全部盤）+ `groups`（各組子目錄大小，已由大到小排序、排除 50MB 以下的項目）。Windows 同一次掃描會重複使用子目錄統計，避免重複走訪。頂層分組存在父子包含關係，不能直接相加；可釋放空間還受硬連結、壓縮和資源回收筒保留影響。讀取 `warnings`，把其中沒讀全的路徑寫進分析結果的 `denied`（報告只渲染 `denied`，不渲染 `warnings`）；被跳過的掛載點在 `summary.overview` 或對話摘要裡說明。讀不到的目錄標 `denied`，需在報告裡列出並提示可能遺漏的容量。

Windows 使用 `py -3` 或 `python`；在 PowerShell 用 `py -3 "$STORAGE_SKILL_DIR/scripts/scan.py" | Out-File -Encoding utf8 storage_scan.json`，後續 JSON 讀取支援 UTF-8 BOM。PowerShell 同樣先設定 `$STORAGE_SKILL_DIR` 為實際絕對目錄。

### Step 2 分析與分級

先看 `system.os` 判斷系統，讀對應的資料佈局參考：macOS 讀 [references/macos.md](references/macos.md)，Windows 讀 [references/windows.md](references/windows.md)，Linux 讀 [references/linux.md](references/linux.md)（說明該系統的檔案存在哪裡、怎麼辨認、歸哪一級）。然後讀 `storage_scan.json` 做這幾件事：

1. **挑出前 5 大**佔用空間的項目，判定類型（系統資產／應用程式本體／應用程式資料／應用程式快取／開發快取／使用者檔案／媒體內容／下載內容／虛擬機器映像檔／資源回收筒／其他）。
2. **識別"神秘大目錄"**：UUID 命名的 Container、不明的隱藏目錄，要追查它屬於哪個 App、裝的是什麼（例如某 97GB 的 UUID Container 實為 Bilibili 離線影片快取）。必要時 `ls`/`du` 深入一層看清楚，但仍維持唯讀。
3. **三級分類 = 清理決策清單，不是全盤點。** 只把"存在'要不要動它'這個決策"的項放進三燈；日常在用的正常應用程式、作業系統本身、大量零碎小檔案沒有清理決策，不進三燈，它們落在磁碟條的藍色「系統及其他」裡。判定標準：
   - 🟢 **可自動清理**：單純的快取、暫存檔、安裝檔殘留、明確可重新產生且不影響功能、不會弄丟使用者資料（pip／uv／npm／Xcode DerivedData 等開發快取、瀏覽器快取）。
   - 🟡 **需人工判斷**：含使用者資料或有判斷成本（離線影片、文件、專案程式碼裡的 node_modules、聊天紀錄、設計稿）。
     - 每項給內容簡介，加上能照著做的處置方式（從應用程式內建清理、系統工具、在檔案管理器手動檢查三者選最合適的寫具體，不湊句數），以及風險提示。
     - 所有黃燈（🟡）項目在服務模式下都會自動顯示「在 Finder／檔案總管／檔案管理器開啟」按鈕，讓使用者切換過去自行檢查、刪除。
     - 該項有一個核對過、刪了不破壞 App 的安全子路徑時（如 Bilibili離線影片的 `.Downloads` 目錄、舊備份目錄），給它 `trash_paths` → 網頁出現「移到垃圾桶」按鈕。黃燈只准移到垃圾桶（可還原），絕不給「直接刪除」。由應用程式託管又沒有安全子路徑的（Chrome／微信）只給開啟按鈕、不給 `trash_paths`。
     - 按鈕下方會自動寫明注意事項（開啟只供檢視、不會刪除；移到垃圾桶可還原，需清空才會釋放空間等）。某項在檔案管理器裡是應用程式內部格式、不方便手動挑選時，給它一個 `open_note` 欄位做客觀說明（會顯示在注意事項裡）。語氣要中性、像產品說明：直接描述「這裡是什麼結構、為什麼不好手動刪、想精細操作該去哪裡」，不要寫成「我發現／提醒注意／看起來像沒有影片」這種顯露檢查過程的話。
   - 🔴 **謹慎清理（有決策但不建議手刪）**：使用者可能想動、但建議別手刪的具體項——重複安裝的應用、想解除安裝的大應用、執行中應用的核心資料等。
     - 每項給"為什麼不建議手刪" + `indirect_release` 寫**具體解除安裝步驟**（內建解除安裝器／Launchpad 長按／按右鍵移到垃圾桶／AppCleaner 清理殘留／可從 App Store 重新安裝等，要能照著做而不是空話）。
     - 應用項給 `app_paths`（真實 `.app` 絕對路徑陣列）→ 網頁出現「在檔案管理器開啟（去解除安裝）」按鈕，定位到 App 讓使用者自行正常解除安裝。
     - 紅燈不給刪除/解除安裝按鈕：應用在系統目錄、可能要管理員密碼、可能有內建解除安裝程式和殘留，由程式代為刪除並不穩妥。
     - 純系統檔案、APFS 快照不要單獨列紅卡（沒有清理決策），歸藍色即可；系統層面的釋放技巧（重新開機釋放置換空間 swap、Time Machine 快照策略、可清除空間自動回收）寫進 `summary.long_term` 長期建議。

不要把專案、git worktree（包括 `.git` 指標檔案）、專案依賴或整個開發工具目錄當作快取。Windows 二次檢視大小也要排除 junction/symlink，不能只看體積或目錄名判斷可刪。pnpm store 優先 `pnpm store prune`，Go 模組快取優先 `go clean -modcache`；不提供整個 store、global 或工具安裝根目錄的刪除按鈕。硬連結不因刪除另一條連結就失效，但也不能把邏輯大小當作一定可釋放的空間。

每個 🟢 項要給：預估釋放空間、清理前需關閉的處理程序、可一鍵複製的清理指令（用移到廢紙簍或 App 自身清理入口的安全方式，謹慎用 `rm`；如用 `rm` 必須是明確的快取子目錄）。

**大小欄位寫乾淨**：`size` / `size_estimate` 用"約 14 GB""合計約 8.6 GB"即可——"約"已表示估算，不要再加"（估算）"，重複且不專業（範本也會自動去掉這種多餘的括號）。可再生屬性已由分級標題和按鈕說明覆蓋，別塞進大小欄位。

### Step 3 產生互動報告

把分析結果以 UTF-8 寫成 analysis JSON（schema 見 `scripts/build_report.py` 頂部註釋）。其中 `system` 把掃描結果裡的 `system` 物件原樣複製，不刪欄位：磁碟總覽和多顆磁碟的清單靠裡面的 `disk_name` 和 `disks` 渲染，刪掉就顯示不出其他磁碟。Windows PowerShell 不用預設 ANSI 寫檔案，用 `Set-Content -Encoding utf8` 或 Python 的 `encoding="utf-8"`；已有中文變成問號的 JSON 必須從原內容重新產生，換字型無法恢復丟失字元。

**🟢 項必須帶 `trash_paths`**（具體可刪的絕對路徑陣列，區別於人類可讀的 `path` 展示欄位）——這是網頁刪除按鈕的前提，漏了按鈕就不出現。

**被符號連結引用的目錄加 `clear_contents: true`**：清理目標被別的路徑以符號連結指著時（如 `~/.cache` → `~/.dev-cache/cache`），給該項加 `"clear_contents": true`，伺服器端只清空目錄裡的內容、保留目錄本身，連結不會懸空；配套指令也只清內容（如 `find <dir> -mindepth 1 -delete`），不給整目錄刪除或移廢紙簍。判斷方法：`ls -ld <路徑>` 看是不是 symlink，或 `realpath <路徑>` 與展示路徑不一致。

**預設用一鍵刪除模式（`server.py`）開啟報告**，因為這個 skill 的核心價值就是網頁上能直接清理：
```bash
python3 "$STORAGE_SKILL_DIR/scripts/server.py" storage_analysis.json   # 自動開瀏覽器，Ctrl+C 停，閒置 30 分鐘自動退出
```
`server.py` 啟動於 127.0.0.1、隨機連接埠與隨機 token。🟢 項給「移到垃圾桶」（可還原）＋「直接刪除」（不可逆，實際釋放量以磁碟統計為準）；🟡 項給「在 Finder 開啟」＋（有安全子路徑時）「移到垃圾桶」。**安全模型——三套白名單，權限從嚴到寬**：`rm` 只允許綠燈 `trash_paths`；`trash` 允許綠燈＋黃燈的 `trash_paths`（黃燈永遠不能 rm）；`open`（在檔案管理器開啟，非破壞性）允許上述全部，加上黃燈的真實 `path`。刪除請求驗證整個批次，限制在使用者目錄內，拒絕主目錄、資料根目錄、連結和專案/worktree；應用安裝目錄僅允許開啟。所有請求都會驗證 Host，操作請求還會驗證 token，每次在瀏覽器點選時都先跳出確認。透過 osascript／SHFileOperationW 移入垃圾桶；macOS 首次會跳出 Finder 自動化授權提示，點選允許即可。

僅當使用者明確只想要一份可分享或留存的唯讀檔案時，才用靜態模式（無刪除按鈕，因為 `file://` 開啟的頁面碰不到檔案系統）：
```bash
python3 "$STORAGE_SKILL_DIR/scripts/build_report.py" storage_analysis.json storage-report.html
```

**排障：網頁上沒有刪除／移到垃圾桶按鈕** = 要麼開的是靜態報告（改用 `server.py`），要麼 🟢 項漏了 `trash_paths`（補上重啟服務）。

報告閱讀流（固定順序）：磁碟總覽卡片（容量 + 進度條 + 三色容量 pills + 系統資訊，純資料）→ 佔用排行 Top5 → 執行建議 → 🟢🟡🔴 三級可摺疊卡片（指令一鍵複製）→ 長期最佳化建議。即"現狀 → 診斷 → 處方 → 操作 → 預防"。

注意 `summary.overview` 要寫成一句話洞察（直接說最大佔用是什麼、能釋放多少），不要重複總/已用/可用數字——那些已在卡片大數字裡顯示。overview 渲染在"執行建議"小節開頭作引子（普通文字），緊接著是 `summary.priority` 優先順序清單。

磁碟進度條把「已用」拆成分段：綠（可自動清理）＋黃（需手動）＋紅（已識別但不建議更動的項目）＋藍（系統及其他，自動以「已用 − 綠 − 黃 − 紅」計算其餘容量），剩下的為可用空間（灰底）。`summary.tier_stats` 的 green／yellow／red 三個值都要以可解析的 GB 數字開頭（如「約 27.8 GB」），腳本會從中取數計算分段；藍色段和「系統及其他」pill 由範本自動計算餘量。

pills 只渲染解析出的純數字（如「約 5.5 GB」），不顯示資料裡的附註，所以 tier_stats 三個值寫乾淨的數字即可，別加"僅已識別項/系統未計"這類道歉式說明——系統檔案本來就歸在藍色段，紅色只放你能量化的 🔴 項（重複應用、可解除安裝大應用等），量不準的系統檔案/快照自然落到藍色。

宿主的沙盒不允許繫結本機連接埠時，先按宿主的流程申請；申請不到就改用靜態模式產生報告，並告訴使用者這次為什麼沒有刪除按鈕。

使用可終止的代管執行工作階段啟動服務，記錄處理程序與連接埠；工具等待逾時不代表服務失敗，先確認已有的處理程序，不要重複啟動。任務結束時停止本次服務並確認連接埠已釋放；只有使用者要繼續使用頁面才保留，並說明 30 分鐘沒有使用會自動結束。

### Step 4 對話裡給摘要

報告產生後，在對話裡用一段話給結論先行的摘要：總可釋放估算、最該先清的 2-3 項、風險最高的一項。細節讓使用者看網頁。

## 依賴與執行前提

- 全部腳本是 **Python 3 標準庫**，零第三方依賴（不需要 pip install）。
- **macOS** 需要 Python 3；先檢查 `python3 --version`。`du`、`diskutil`、`osascript` 由系統提供。
- **Windows** 預設沒裝 Python——需先裝 Python 3，且指令多為 `python` 或 `py -3`（不是 `python3`）。本 skill 指令範例寫的是 `python3`，在 Windows 上自動改用 `python` / `py -3`。
- **Linux** 內建 python3、`du`；磁碟資訊用 GNU `df`（BusyBox／Alpine 的 df 不支援時退回根分割區資訊）；移到垃圾桶需 `gio`（GNOME 內建）或 `trash-cli`，開啟資料夾需 `xdg-open`。
- 本 skill 是 **agent 驅動**：掃描出資料後由當前 Agent 做分級分析，不是雙擊就能用的獨立 App。

## 平台狀態

- **macOS**：完整實作並實測（掃描／報告／一鍵刪除全部驗證過）。
- **Windows**：程式碼已寫（`scan.py` 的 `scan_windows`、`server.py` 的 `_trash_windows` 走 `SHFileOperationW`），包含社群 Windows 實機回報對應的修正；自動化驗證見儲存庫 CI，資源回收筒的桌面互動仍需按目前這台機器核對。首次在 Windows 執行要核對：目標目錄路徑、`os.scandir` 大小、使用資源回收筒刪除是否正常。多磁碟機代號已支援（主盤分段條 + 其他盤列表）。
- **Linux**：新增支援（`scan_linux` + `gio trash` / `xdg-open`）。**僅在 Ubuntu 26.04.1 LTS + GNOME + ZFS 單機實測**（掃描 / 報告 / 服務模式 / `POST → gio trash → 資源回收筒` 流程驗證過）；依賴 GNU coreutils、GIO 或 trash-cli、xdg-open。掃描目標含 Debian 系路徑（`~/snap` 等，無 snap 的發行版自動跳過）；`references/linux.md` 的清理範例已標註 Debian/Ubuntu 與 Fedora/Arch 的寫法差異；KDE/XFCE、無桌面、Fedora/Arch/Alpine、非 ZFS 檔案系統均未實機測過；磁碟彙總對 ext4、btrfs、ZFS 和外接盤的 `df` 輸出有回歸測試。

## 長期最佳化建議素材（寫進報告 summary.long_term）

- 定期清理：`brew cleanup`、Xcode DerivedData、瀏覽器快取
- 視覺化工具：DaisyDisk、GrandPerspective、OmniDiskSweeper
- 大檔案歸檔到外接盤 / iCloud / NAS；macOS「系統設定 > 通用 > 儲存空間」的最佳化選項
- Linux：`sudo apt autoremove && sudo apt clean`（Fedora：`dnf clean all`；Arch：`pacman -Sc`）、`journalctl --vacuum-size=200M`、清 snap 舊版本、清 `~/.cache`
