# TaskFlow 架構

## 總覽

Express REST API + React 前端。所有端點掛在 `/api/` 下，JSON in/out。

## Routes

| Method | Path | 說明 |
|---|---|---|
| GET | /api/tasks | 列表 |
| POST | /api/tasks | 建立 |
| PATCH | /api/tasks/:id | 更新 |
| DELETE | /api/tasks/:id | 刪除 |

## 部署

Vercel serverless functions，`vercel.json` 設定 rewrites。
