# 台灣村里選舉投票率型態分析與預測

Taiwan Village-Level Election Turnout Pattern Analysis and Prediction

東吳大學｜人工智慧概論｜A11 組

## 一、專題簡介

本研究以台灣 2016 至 2026 年的村里選舉投票率、人口結構及教育程度等資料為基礎，運用資料分析與機器學習方法，探討不同村里的投票率型態、相關特徵及模型預測表現。

研究方法包含：

- 資料前處理與村里資料整合
- 歷史投票率趨勢分析
- K-means 分群分析
- Linear Regression 線性迴歸
- Random Forest 隨機森林
- 模型效能比較與誤差分析
- 2028 年投票率情境估計
- 互動式網頁視覺化與雲端部署

本專題將各組員的研究成果整合至互動式網站，提供研究結果展示、模型比較及村里層級查詢功能。

## 二、線上成果展示

正式網站：

https://taiwan-election-preodict.onrender.com/

未來選舉情境估計：

https://taiwan-election-preodict.onrender.com/future

使用者可直接透過瀏覽器開啟網站，無須安裝 Python 或其他套件。

注意：本網站使用 Render 免費方案，若服務長時間未使用，首次開啟可能需要較長的載入時間。

## 三、系統開發技術

| 技術 | 用途 |
|---|---|
| Python | 資料處理與後端程式開發 |
| Pandas | 資料清理、統整與分析 |
| NumPy | 數值運算 |
| Scikit-learn | 機器學習模型與模型推論 |
| Joblib | 載入既有模型 |
| Flask | 網站後端與資料 API |
| HTML | 網頁結構 |
| CSS | 網頁樣式與響應式設計 |
| JavaScript | 網頁互動與資料呈現 |
| Plotly | 互動式資料視覺化 |
| GitHub | 程式碼版本管理 |
| Render | 網站雲端部署 |
| Gunicorn | 正式部署環境的 WSGI 伺服器 |

## 四、完整研究與系統執行流程

本專題分為資料處理、機器學習分析、成果整合與網站部署四個階段。

```mermaid
```mermaid
flowchart TD
    A["選舉、人口<br/>與教育資料"] --> B["資料清理<br/>村里鍵統一"]

    B --> C["Linear<br/>Regression"]
    B --> D["K-means<br/>分群分析"]
    B --> E["Random<br/>Forest"]

    C --> F["研究成果整合"]
    D --> F
    E --> F

    F --> G["標準化<br/>CSV 資料"]

    G --> H["既有模型推論<br/>2028 年情境估計"]
    G --> I["Flask 後端<br/>資料 API"]
    H --> I

    I --> J["HTML、CSS<br/>JavaScript"]
    J --> K["Plotly<br/>互動式圖表"]
    K --> L["GitHub 版本管理<br/>Render 雲端部署"]
```

### 主要研究程式與檔案

| 檔案 | 功能 |
|---|---|
| `build_dataset.py` | 原始資料整理與建模資料建立 |
| `linear_regression.py` | 線性迴歸建模與效能評估 |
| `投票率變化與分群.ipynb` | 投票率變化分析與 K-means 分群 |
| `random_forest.py` | 隨機森林建模、超參數搜尋及誤差分析 |
| `rf_best_model_2026.pkl` | 組員已完成訓練的 Random Forest 模型 |
| `integrate_data.py` | 整合各組員研究輸出並產生標準化 CSV |
| `future_forecast.py` | 載入既有模型並產生 2028 年情境估計 |
| `app.py` | Flask 網站主程式 |
| `wsgi.py` | 網站部署入口 |
| `templates/` | HTML 網頁模板 |
| `static/` | CSS、JavaScript 及相關靜態資源 |
| `data/processed/` | 已完成整合的研究資料 |
| `requirements.txt` | 網站執行所需的 Python 套件 |
| `README.md` | 程式執行與使用說明 |

原始研究程式、模型及相關資料另隨完整專題成果繳交。資料來源、前處理及模型設計的詳細說明，請參閱期末專題書面報告及各組員的研究紀錄。

GitHub 上的部署版本主要包含網站前後端程式及已整合完成的資料，不等同於完整的原始研究專案。

## 五、本機執行環境

建議使用以下環境執行網站：

- Python 3.11，建議 3.11.9
- macOS 或 Windows
- Visual Studio Code（建議）
- Chrome 或其他現代網頁瀏覽器

網站所需套件統一記錄於 `requirements.txt`。

## 六、本機執行方式（macOS）

下載或解壓縮網站專案後，使用終端機進入包含 `app.py` 與 `requirements.txt` 的專案根目錄。

### 1. 建立虛擬環境

```bash
python3 -m venv .venv
```

### 2. 啟用虛擬環境

```bash
source .venv/bin/activate
```

### 3. 安裝所需套件

```bash
python -m pip install -r requirements.txt
```

### 4. 啟動 Flask 網站

```bash
python app.py
```

### 5. 開啟瀏覽器

在瀏覽器輸入：

http://127.0.0.1:8000

即可使用網站功能。

若要停止網站，請於終端機按下 `Control + C`。

## 七、本機執行方式（Windows）

使用 PowerShell 進入包含 `app.py` 的專案根目錄。

確認已安裝 Python 3.11 後，執行以下指令：

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

如果 PowerShell 無法啟用虛擬環境，也可以直接使用虛擬環境內的 Python：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

完成後，開啟瀏覽器：

http://127.0.0.1:8000

若要停止網站，請於終端機按下 `Ctrl + C`。

## 八、網站功能與使用說明

網站共提供六項主要功能。

### 1. 研究總覽

呈現研究背景、資料整合成果、全國歷史投票率趨勢及村里分群結果，協助使用者快速了解整體研究內容。

### 2. 歷史投票率

使用者可依照頁面提供的地區選單，查閱不同地區與選舉年度的投票率變化，觀察總統選舉與地方選舉之間的差異。

### 3. K-means 分群

呈現依歷史投票率型態所建立的三種村里群組：

- 大選動員型
- 穩定高投票型
- 穩定低投票型

透過互動式圖表比較不同群組的投票率趨勢、人口特徵及地區分布。

### 4. 模型比較

呈現不同預測方法的效能與誤差分析，包括：

- 歷史投票率基準
- Linear Regression
- Random Forest
- MAE、RMSE、R² 等評估指標
- 預測值與實際值比較
- 誤差分布
- 特徵分析
- 縣市誤差比較

部分模型與年度的結果屬於探索性評估，詳細解讀請參閱書面報告及網站註記。

### 5. 村里查詢

依序選擇：

1. 縣市
2. 鄉鎮市區
3. 村里

即可查詢該村里的歷史投票率、人口特徵、分群結果及相關研究資訊。

### 6. 未來選舉預測

提供 2028 年總統選舉的村里投票率情境估計。

使用者依序選擇縣市、鄉鎮市區及村里，即可查看：

- 2028 年投票率情境估計
- 2026 年實際投票率
- 2024 年實際投票率
- 代理選舉人數
- 青年人口比例
- 高齡人口比例
- 教育程度比例

若村里缺少必要的歷史資料或人口特徵，系統不會強制產生估計值。

## 九、2028 年投票率情境估計

本系統直接使用組員已完成訓練的 Random Forest 相對投票率模型 `rf_best_model_2026.pkl`，未重新訓練預測模型。

原始模型使用 2018、2020、2022 及 2024 年相關資料建立。2026 年實際投票率不參與原始模型訓練及超參數選擇，而是用於回溯評估，並於後續 2028 年情境估計中作為歷史輸入。

情境估計採用以下假設：

- 2026 年人口結構作為 2028 年代理資料。
- 沿用既有建模資料的教育比例。
- 以 2026 年選舉人數作為代理選舉人數。
- 假設人口變化率為零。
- 使用 2026 年實際投票率作為前次投票率。
- 使用 2024 年實際投票率作為前次同類選舉投票率。
- 以 2024 年建模樣本的全國加權投票率作為基準。
- 將情境估計結果限制在 0% 至 100% 之間。

本次研究成果包含：

| 項目 | 結果 |
|---|---:|
| 2026 年村里樣本數 | 7,763 |
| 2028 年可估計村里數 | 7,714 |
| 無法估計村里數 | 49 |
| 情境估計涵蓋率 | 99.37% |
| 2028 年加權投票率情境估計 | 71.87% |

上述結果屬於特定資料與假設下的模型情境估計，並非官方選舉數據，也不代表對未來實際投票率的保證。

## 十、重新產生網站整合資料（選用）

若僅需操作網站或展示專題成果，可直接使用已提供的 CSV 與 JSON，無須執行本節，也無須重新訓練模型。

如需重新產生整合資料，應使用完整研究專案，保留各組員原始輸出資料、模型檔及原有資料夾結構。

確認已依各組員研究說明準備相關資料及套件後，在完整研究專案根目錄依序執行：

```bash
python integrate_data.py
python future_forecast.py
python app.py
```

其中：

- `integrate_data.py`：整合各組員研究結果並產生 11 份核心標準化 CSV。
- `future_forecast.py`：直接載入已訓練的 Random Forest 模型，重現既有預測結果並產生 2028 年情境估計。
- `app.py`：讀取已整合的資料並提供網站服務。

原始 Random Forest 模型的儲存版本為 Scikit-learn 1.8.0。若需重新執行模型推論，建議使用與模型相容的版本，並先驗證原有模型結果是否能正確重現。

```bash
python -m pip install scikit-learn==1.8.0
```

請僅載入由本組提供且來源可信的模型檔案。

2028 年情境估計主要輸出檔案：

- `data/processed/future_predictions_2028.csv`
- `data/processed/future_backtest_2026.csv`
- `data/processed/future_forecast_summary.json`

上述輸出供網站直接讀取，因此正式部署不需要重新執行模型推論或模型訓練。

## 十一、Render 雲端部署方式

將網站部署版本的所有檔案及子資料夾上傳至 GitHub Repository，並連接 Render Web Service。

部署設定如下：

| 設定項目 | 設定內容 |
|---|---|
| Runtime | Python 3 |
| Root Directory | 留空（若 app.py 位於 Repository 根目錄） |
| Branch | main |
| Build Command | `pip install -r requirements.txt` |
| Python Version | 3.11.9 |
| Instance Type | Free |

Start Command：

```bash
gunicorn --workers 1 --threads 2 --bind 0.0.0.0:$PORT wsgi:app
```

Python 版本可透過 `.python-version` 指定；若未上傳該檔案，可依 Render 設定方式指定 Python 3.11.9。

部署版本使用已整合完成的 CSV 與 JSON，不需要使用者另外提供模型檔案或 API Key。

## 十二、網站更新方式

若修改 HTML、CSS、JavaScript 或網站程式，可將更新後的檔案提交至 GitHub 的 `main` 分支。

若 Render 已啟用 Auto-Deploy，提交新版本後將自動觸發部署；否則可透過 Render 後台手動部署最新版程式。

若更新的是研究資料或模型輸出，須先完成資料整合或相關推論，再將更新後的資料檔提交至 GitHub。

部署完成後，重新整理正式網站並檢查相關功能。

## 十三、系統驗證方式

部署或本機啟動後，建議依序確認：

- [ ] 首頁可正常開啟。
- [ ] 研究總覽可正確顯示。
- [ ] 歷史投票率圖表可正常操作。
- [ ] K-means 分群結果可正常顯示。
- [ ] 模型比較功能可正常使用。
- [ ] 村里查詢的地區選單可正常操作。
- [ ] `/future` 頁面可正常開啟。
- [ ] 2028 年情境估計可依村里顯示。
- [ ] 資料不足的村里不產生不實估計值。

如需驗證模型與實驗數據，請參閱書面報告附錄 F 的研究重現及核對說明。

## 十四、研究限制與使用注意事項

- 本研究僅針對村里層級的整體投票率進行分析，不代表個別選民的投票行為。
- 研究結果不代表變數之間具有因果關係。
- 部分年度教育資料的統計時間晚於選舉日期，屬於研究限制。
- 2026 年模型結果屬於選後回溯評估，而非選前公開的實際預測。
- 2028 年結果屬於假設條件下的情境估計，尚未納入未來實際人口變化、候選人、選情或政治事件等因素。
- 網站採用響應式設計，但尚未完成所有行動裝置及瀏覽器的相容性測試。
- 本系統僅供課程專題研究與學術展示，不作為選民鎖定、政治動員或個人投票行為推論的用途。

## 十五、專題成果與相關文件

本專題完整繳交內容包含：

1. 期末口頭報告簡報（PDF）
2. 期末專題書面報告（PDF）
3. 完整研究與網站實作程式碼
4. 實驗資料集及資料來源說明
5. 研究結果、圖表與網站連結
6. 程式執行與使用說明（README.md）

詳細研究背景、文獻探討、模型設計、實驗結果、組員分工及生成式 AI 使用與驗證方式，請參閱 A11 組期末專題書面報告。

---

東吳大學 人工智慧概論 A11 組

本專題僅供學術研究與課程成果展示使用。
