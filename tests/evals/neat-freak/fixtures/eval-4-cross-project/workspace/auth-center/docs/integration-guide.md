# auth-center 串接指南

下游應用串接統一登入的步驟。

## 串接流程（Authorization Code Flow）

1. 註冊應用拿 client_id / client_secret
2. 引導使用者到 `GET /authorize?client_id=...&redirect_uri=...`
3. 回呼拿 code，`POST /token` 換 access token
4. 用 token 呼叫 `GET /userinfo`

## API 速查表

| Method | Path | 說明 |
|---|---|---|
| GET | /authorize | 授權頁 |
| POST | /token | code 換 token |
| GET | /userinfo | 使用者資訊 |
| POST | /revoke | 撤銷 |

## 錯誤碼

- `invalid_client` — client_id 不存在
- `invalid_grant` — code 過期或已用
