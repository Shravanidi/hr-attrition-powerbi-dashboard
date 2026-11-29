"""
Prepare the IBM HR Attrition data for Power BI.

These are the same steps you do in Power Query (see docs/POWER_BI_BUILD_GUIDE.md).
Use this script to check your Power Query output, or load the prepared file
directly if you are short of time.

Run:  python scripts/prepare_data.py
In:   data/raw/hr_employee_attrition.csv
Out:  data/prepared/employees.csv
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "raw" / "hr_employee_attrition.csv", encoding="utf-8-sig")

# 1. Drop columns that have the same value in every row (no information)
constant = [c for c in df.columns if df[c].nunique() == 1]
df = df.drop(columns=constant)
print("Dropped constant columns:", constant)

# 2. Replace number codes with readable labels (codes are documented by IBM)
labels = {
    "Education": {1: "Below College", 2: "College", 3: "Bachelor", 4: "Master", 5: "Doctor"},
    "EnvironmentSatisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "JobInvolvement": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "JobSatisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "RelationshipSatisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "PerformanceRating": {1: "Low", 2: "Good", 3: "Excellent", 4: "Outstanding"},
    "WorkLifeBalance": {1: "Bad", 2: "Good", 3: "Better", 4: "Best"},
}
for col, mapping in labels.items():
    df[col] = df[col].map(mapping)
df["BusinessTravel"] = df["BusinessTravel"].str.replace("_", " ").str.replace("Non-Travel", "Non Travel")

# 3. Helper columns used on the dashboard
df["AttritionFlag"] = (df["Attrition"] == "Yes").astype(int)
df["AgeBand"] = pd.cut(df["Age"], [17, 25, 35, 45, 60], labels=["18-25", "26-35", "36-45", "46-60"]).astype(str)
df["IncomeBand"] = pd.cut(df["MonthlyIncome"], [0, 3000, 5000, 8000, 100000],
                          labels=["Under 3K", "3K-5K", "5K-8K", "Over 8K"]).astype(str)
df["TenureBand"] = pd.cut(df["YearsAtCompany"], [-1, 1, 3, 5, 10, 100],
                          labels=["0-1 yrs", "2-3 yrs", "4-5 yrs", "6-10 yrs", "10+ yrs"]).astype(str)

out = ROOT / "data" / "prepared" / "employees.csv"
out.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out, index=False)
print(f"{len(df)} employees, {df.shape[1]} columns -> {out}")
print(f"Attrition rate: {df.AttritionFlag.mean():.1%} ({df.AttritionFlag.sum()} of {len(df)})")
