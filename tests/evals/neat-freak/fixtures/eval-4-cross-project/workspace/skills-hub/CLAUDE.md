# skills-hub

團隊 skill 發布中心：同步、安裝、管理團隊共享的 agent skills。

## 技術棧

- Bash（setup.sh 安裝器）+ React 管理前端

## 啟動

```bash
./setup.sh          # 安裝 / 更新本機 skills
cd web && pnpm dev  # 管理前端 :5173
```

## 認證

透過 auth-center 的 Authorization Code Flow 登入（瀏覽器跳轉回呼）。
