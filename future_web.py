"""Read the offline future forecast; no training during web requests."""
from pathlib import Path
import json
import pandas as pd
from flask import jsonify,render_template,request

def register_future(app,base):
    folder=Path(base)/"data"/"processed"
    def read_data():
        summary_file=folder/"future_forecast_summary.json"
        forecast_file=folder/"future_predictions_2028.csv"
        if not (summary_file.exists() and forecast_file.exists()):
            raise ValueError("尚未建立 2028 預測。請先在 Terminal 執行 python future_forecast.py。")
        summary=json.loads(summary_file.read_text(encoding="utf-8"))
        df=pd.read_csv(forecast_file,encoding="utf-8-sig")
        if summary.get("model_source")!="team_pretrained":
            raise ValueError("這是先前重新訓練版本的輸出，請先執行新版 python future_forecast.py，改用組員原模型。")
        if summary.get("year")!=2028 or len(df)!=summary.get("total"):
            raise ValueError("2028 預測檔與摘要不一致，請重新執行預測程式。")
        return summary,df
    def records(df):
        return json.loads(df.to_json(orient="records",force_ascii=False,double_precision=8))

    @app.get("/future")
    def future_page():
        return render_template("future.html")

    @app.get("/api/future")
    def future_summary():
        summary,df=read_data()
        national=pd.read_csv(folder/"national_turnout.csv",encoding="utf-8-sig")
        return jsonify({"summary":summary,"national":records(national),
                        "counties":sorted(df["縣市名"].unique().tolist())})

    @app.get("/api/future/areas")
    def future_areas():
        _,df=read_data()
        county=request.args.get("county","")
        district=request.args.get("district","")
        key=request.args.get("key","")
        if key:
            result=df[df["村里鍵"].eq(key)]
            if result.empty:
                raise ValueError("此村里不在 2026 研究樣本範圍。")
            return jsonify({"result":records(result)[0]})
        df=df[df["縣市名"].eq(county)]
        if df.empty:
            raise ValueError("找不到指定縣市。")
        if not district:
            return jsonify({"districts":sorted(df["鄉鎮市區名"].unique().tolist())})
        df=df[df["鄉鎮市區名"].eq(district)]
        if df.empty:
            raise ValueError("找不到指定行政區。")
        return jsonify({"villages":records(df[["村里名","村里鍵"]].sort_values("村里名"))})
