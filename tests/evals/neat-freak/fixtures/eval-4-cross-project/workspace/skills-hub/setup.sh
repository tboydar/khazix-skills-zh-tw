#!/usr/bin/env bash
set -euo pipefail
AUTH_BASE="${AUTH_BASE:-https://auth.internal.example.com}"

# 2026-06 起改用 Device Flow 登入：無瀏覽器的伺服器也能裝 skills
login() {
  resp=$(curl -s -X POST "$AUTH_BASE/device/code" -d "client_id=skills-hub")
  user_code=$(echo "$resp" | jq -r .user_code)
  device_code=$(echo "$resp" | jq -r .device_code)
  echo "開啟 $AUTH_BASE/device/verify 輸入程式碼: $user_code"
  while true; do
    tok=$(curl -s -X POST "$AUTH_BASE/device/token" -d "device_code=$device_code")
    echo "$tok" | jq -e .access_token >/dev/null && break || sleep 5
  done
  echo "$tok" | jq -r .access_token > ~/.skills-hub/token
}

sync_skills() {
  # 同步到 Claude Code 與 Codex 兩個目標
  rsync -a skills/ ~/.claude/skills/
  rsync -a skills/ ~/.codex/skills/
}

login && sync_skills
