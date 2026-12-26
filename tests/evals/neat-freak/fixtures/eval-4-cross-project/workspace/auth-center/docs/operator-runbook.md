# auth-center 維運手冊

## 基本功能檢查

```bash
curl -s localhost:7000/healthz
curl -s localhost:7000/authorize?client_id=demo | head
```

## 環境變數

DATABASE_URL / JWT_SECRET / TOKEN_TTL —— 見 CLAUDE.md 表。
