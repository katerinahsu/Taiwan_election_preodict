from pathlib import Path
import json
import pandas as pd

class DataService:
    def __init__(self, folder):
        folder = Path(folder)
        def read(filename):
            return pd.read_csv(folder / filename, encoding="utf-8-sig")
        self.history = read("turnout_history.csv")
        self.profiles = read("village_profiles.csv")
        self.metrics = read("model_metrics.csv")
        self.predictions = read("model_predictions.csv")
        self.national = read("national_turnout.csv")
        self.quality = read("data_quality.csv")
        self.importance = read("rf_feature_importance.csv")
        self.coefficients = read("lr_coefficients.csv")
        self.county_errors = read("county_errors.csv")
        self.cluster_errors = read("cluster_errors_2024.csv")
        self.split = read("validation_split.csv")
        self.regular = self.history.loc[~self.history["跨村里"].astype(bool)]
        self.areas = self.profiles[["縣市名", "鄉鎮市區名", "村里名", "村里鍵"]]
        self.eligible = self.profiles.loc[~self.profiles["群組"].str.startswith("未分群", na=False)]
        self.counties = sorted(self.areas["縣市名"].unique().tolist())

    @staticmethod
    def rows(df):
        return json.loads(df.to_json(orient="records", force_ascii=False, double_precision=10))

    def overview(self):
        counts = self.profiles.groupby("群組").size().rename("村里數").reset_index()
        return {"rows": len(self.history), "villages": len(self.profiles),
                "classified": len(self.eligible), "county_count": len(self.counties),
                "years": self.national["選舉年"].tolist(),
                "national": self.rows(self.national), "counts": self.rows(counts),
                "quality": self.rows(self.quality), "counties": self.counties}

    def areas_for(self, county="", district=""):
        df = self.areas
        if not county:
            return {"counties": self.counties}
        if county not in self.counties:
            raise ValueError("找不到指定縣市")
        df = df[df["縣市名"].eq(county)]
        if not district:
            return {"districts": sorted(df["鄉鎮市區名"].unique().tolist())}
        df = df[df["鄉鎮市區名"].eq(district)]
        if df.empty:
            raise ValueError("找不到指定行政區")
        return {"villages": self.rows(df[["村里名", "村里鍵"]].sort_values("村里名"))}

    def trends(self, county="", district=""):
        df = self.history
        if county:
            df = df[df["縣市名"].eq(county)]
        if district:
            if not county:
                raise ValueError("請先選擇縣市")
            df = df[df["鄉鎮市區名"].eq(district)]
        if df.empty:
            raise ValueError("找不到指定地區")
        result = df.groupby(["選舉年", "選舉類型"], as_index=False)[["投票數", "選舉人數"]].sum()
        result["投票率"] = result["投票數"] / result["選舉人數"] * 100
        return {"rows": self.rows(result)}

    def clusters(self):
        groups = self.eligible[["村里鍵", "群組"]]
        hist = self.regular[self.regular["選舉年"].le(2024)].merge(groups, on="村里鍵", validate="many_to_one")
        curves = hist.groupby(["群組", "選舉年"], as_index=False)["投票率"].mean()
        latest = hist[hist["選舉年"].eq(2024)]
        columns = ["青年比例", "首投族比例", "高齡比例", "大專以上比例"]
        means = latest.groupby("群組")[columns].mean().mul(100).reset_index()
        sample_counts = latest.groupby("群組")[columns].count().reset_index()
        cluster_summary = self.eligible.groupby("群組", as_index=False).agg(
            村里數=("村里鍵", "size"), 總統平均=("總統平均", "mean"),
            九合一平均=("九合一平均", "mean"), 大選落差=("大選落差", "mean"))
        county_counts = self.eligible.groupby(["縣市名","群組"]).size().rename("村里數").reset_index()
        return {"curves":self.rows(curves), "means":self.rows(means),
                "sample_counts":self.rows(sample_counts), "summary": self.rows(cluster_summary),
                "county_counts":self.rows(county_counts), "unclassified":len(self.profiles)-len(self.eligible)}

    def models(self, year, model=None):
        if year not in (2022, 2024, 2026):
            raise ValueError("預測年份必須為 2022、2024 或 2026")
        metrics = self.metrics[self.metrics["預測年份"].eq(year)].sort_values("MAE")
        if model is None:
            model = "RF-相對"
        if model not in metrics["模型"].tolist():
            raise ValueError("找不到指定模型")
        df = self.predictions[self.predictions["選舉年"].eq(year) & self.predictions["納入評估"].astype(bool)]
        detail = df[["實際投票率", "預測_"+model, "誤差_"+model]].dropna()
        county = self.county_errors[(self.county_errors["預測年份"].eq(year)) &
                                    self.county_errors["模型"].eq(model)].sort_values("MAE", ascending=False)
        importance = self.importance[(self.importance["預測年份"].eq(year)) &
                                     self.importance["模型"].eq(model)].sort_values("排名").head(12)
        coefficients = self.coefficients[self.coefficients["模型"].eq(model)]
        coefficients = coefficients.assign(abs_coef=coefficients["標準化係數"].abs()).sort_values("abs_coef", ascending=False).head(12)
        cluster_errors = self.cluster_errors[self.cluster_errors["模型"].eq(model)] if year==2024 else self.cluster_errors.iloc[:0]
        return {"model":model, "metrics":self.rows(metrics),
                "actual":detail["實際投票率"].tolist(),
                "predicted":detail["預測_"+model].tolist(),
                "errors":detail["誤差_"+model].tolist(),
                "sample_count":len(detail), "county":self.rows(county),
                "importance":self.rows(importance), "coefficients":self.rows(coefficients),
                "cluster_errors":self.rows(cluster_errors),
                "split":self.rows(self.split)}

    def village(self, key):
        profile = self.profiles[self.profiles["村里鍵"].eq(key)]
        if profile.empty:
            raise ValueError("找不到指定村里")
        hist = self.regular[self.regular["村里鍵"].eq(key)].sort_values("選舉年")
        pred = self.predictions[self.predictions["村里鍵"].eq(key)].sort_values("選舉年")
        return {"profile":self.rows(profile)[0],
                "history":self.rows(hist),
                "predictions":self.rows(pred)}
