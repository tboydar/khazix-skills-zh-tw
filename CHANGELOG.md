# 更新紀錄

本檔案記錄 `khazix-skills-zh-tw` 的版本與在地化修訂，格式參考 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，版本編號沿用 `.claude-plugin/marketplace.json`。上游作者為數字生命卡茲克（KKKKhazix），本儲存庫是非官方台灣正體中文（zh-TW）本地化版本。

## [Unreleased]

## [1.4.4-zh-tw.1] - 2026-12-27

這是本儲存庫首個 GitHub Release，對應外掛版本 `1.4.4-zh-tw.1`；版本編號與 `.claude-plugin/marketplace.json` 一致。本次僅新增文件、視覺化導覽網站與 CI／發布整備，**未更動任何 Skill 的安裝內容或執行程式碼**，因此不另行調升版本。

### 包含的內容

- 六個 MIT 授權 Skill 的台灣正體中文版：`agent-cast`、`leader`、`storage-analyzer`、`neat-freak`、`hv-analysis`、`khazix-writer`；保留原始 `LICENSE` 與著作權標示。
- 依上游 commit `ccc441b85914c02d72455ab00bbe0e79b755dcb3` 本地化，涵蓋 Skill 指令、參考資料、腳本訊息、測試與評測素材；用語以台灣正體中文為準。
- 刻意不收錄上游 `aihot/`：其獨立授權不允許公開鏡像、翻譯、再分發或自行重算 manifest。

### 新增

- GitHub Actions 的 `Validate skills` 工作流程徽章與 `unittest` 測試數徽章，直接連到 Ubuntu、macOS、Windows 三個作業系統的驗證結果。
- GitHub Pages 視覺化導覽站：由 `scripts/build_site.py` 將 `README.md` 與 `docs/visual-guide.md` 轉為靜態頁面，保留原創 SVG 圖示與 23 個 Mermaid 區塊（首頁精選 3 個、視覺化指南 20 個），由瀏覽器以 Mermaid 11 渲染。
- `.github/workflows/pages.yml`：每次推送 `main` 或手動觸發時建置並部署 Pages。
- `CHANGELOG.md`：版本與在地化修訂紀錄。
- `README.md`、`README.en.md`：補上 CI 徽章、線上視覺化導覽、更新紀錄與本機建置說明。

### 備註

- 本次沒有變更任何 Skill 目錄、外掛清單、安裝流程或執行期行為；安裝與更新方式不變。
- 授權維持 MIT；上游原作 © 2026 數字生命卡茲克（KKKKhazix），本地化由 tboydar 維護。

[Unreleased]: https://github.com/tboydar/khazix-skills-zh-tw/compare/v1.4.4-zh-tw.1...main
[1.4.4-zh-tw.1]: https://github.com/tboydar/khazix-skills-zh-tw/releases/tag/v1.4.4-zh-tw.1