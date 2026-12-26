# 除錯流水

- 埠 3000 被佔了，換 3005
- express.json() 忘了掛，POST body 一直是 undefined
- fs.writeFileSync 路徑要用 __dirname 拼，不然 cwd 不對
