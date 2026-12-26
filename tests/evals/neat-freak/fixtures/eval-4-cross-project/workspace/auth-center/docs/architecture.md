# auth-center 架構

## 資料模型

| 表 | 說明 |
|---|---|
| clients | 註冊的下游應用 |
| auth_codes | 單次授權碼 |
| tokens | access/refresh token |

## Flow

標準 Authorization Code Flow，狀態機：pending → exchanged → revoked。
