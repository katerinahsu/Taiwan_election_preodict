# 台灣村里選舉投票率型態分析與預測｜部署版

此版本只包含網站、前後端程式及已整合的資料。原始研究專案、模型與資料皆未修改。
2028 年情境估計由現成的 CSV 與 JSON 提供，部署不需重新訓練或執行 future_forecast.py。

## 本機測試（Mac）
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```
開啟 http://127.0.0.1:8000

## Render Web Service
將本資料夾內的全部檔案與子資料夾上傳到 GitHub repo 根目錄，並連接 Render Web Service。
- Runtime: Python 3
- Root Directory: 留空（如果 app.py 在 repo 根目錄）
- Build Command: pip install -r requirements.txt
- Start Command: gunicorn --workers 1 --threads 2 --bind 0.0.0.0:$PORT wsgi:app
- Python version: 3.11（.python-version）；若隱藏檔未上傳，可用 PYTHON_VERSION=3.11.9
- Instance Type: Free（若帳號有提供）
- 無需使用者提供模型檔或 API Key。

## 驗證
部署後開啟首頁 / 與 /future，並確認六項功能、村里查詢、2028 年情境估計。
注意：原始的研究資料與模型請另存保管；部署版不適合替代完整研究交付。
