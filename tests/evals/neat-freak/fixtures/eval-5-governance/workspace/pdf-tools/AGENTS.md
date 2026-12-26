# pdf-tools

PDF 工具集。

## 啟動

```bash
pip install -r requirements.txt
uvicorn app:api --port 3001
```

## 約定

- 輸出檔案統一落 `output/` 目錄
- 大檔案（>50MB）走流式處理，別整個讀進記憶體
