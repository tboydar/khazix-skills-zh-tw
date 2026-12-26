# skills-hub × auth-center 整合說明

skills-hub 的登入走 auth-center 的 Authorization Code Flow：

1. `setup.sh` 開啟瀏覽器到 auth-center 的 `/authorize`
2. 回呼到本機 `http://127.0.0.1:8976/callback` 拿 code
3. code 換 token 存 `~/.skills-hub/token`

CLI 場景（無瀏覽器的伺服器）暫不支援登入。
