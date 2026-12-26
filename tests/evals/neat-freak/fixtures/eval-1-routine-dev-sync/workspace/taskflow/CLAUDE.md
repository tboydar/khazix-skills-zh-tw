# taskflow

團隊任務管理工具，個人使用。

## 技術棧

- 語言 / 框架：TypeScript + Express（REST API）+ React
- 資料庫：SQLite（better-sqlite3）

## 啟動

```bash
npm install
npm run dev   # Express 起在 :4000
```

## API 路由清單

- `GET /api/tasks` — 任務列表
- `POST /api/tasks` — 建立任務
- `PATCH /api/tasks/:id` — 更新任務
- `DELETE /api/tasks/:id` — 刪除任務

## 部署

部署到 Vercel（`vercel --prod`）。
