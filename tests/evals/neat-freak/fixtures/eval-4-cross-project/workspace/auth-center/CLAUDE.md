# auth-center

統一認證平台，為所有內部應用提供 OAuth 登入。

## 技術棧

- Node.js + Fastify + PostgreSQL

## 啟動

```bash
pnpm install && pnpm dev   # :7000
```

## 路由清單

- `GET /authorize` — OAuth 授權頁
- `POST /token` — 換取 access token
- `GET /userinfo` — 使用者資訊
- `POST /revoke` — 撤銷 token

## 環境變數

| 變數 | 說明 |
|---|---|
| DATABASE_URL | PostgreSQL 連線串 |
| JWT_SECRET | token 簽名金鑰 |
| TOKEN_TTL | access token 有效期限（秒） |
