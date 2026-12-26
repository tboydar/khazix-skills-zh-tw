# flasknotes

極簡筆記 API，個人自用。

## 執行

```bash
pip install -r requirements.txt
python main.py
# http://localhost:5000
```

## 技術棧

Flask 3，記憶體 list 儲存（重啟即清空）。

## 功能

- `GET /notes` 列出全部筆記
- `POST /notes` 新增筆記

## 約定

- 單檔案 main.py，先不拆模組
- 中文註釋
