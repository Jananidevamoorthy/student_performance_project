"""Run after main.py with the original project data."""
import json
import pandas as pd
from loader import OUT, ROOT, SUBJECTS
from analysis import average, calculate_grade

raw = pd.read_csv(ROOT / "data/student_performance.csv")
df = pd.read_csv(OUT / "cleaned_students.csv", keep_default_na=False)
summary = json.loads((OUT / "summary.json").read_text())
assert len(raw) == 510 and len(raw.drop_duplicates()) == len(df) == 500
assert df.Student_ID.is_unique and not df.eq("").any().any()
original = raw.drop_duplicates().set_index("Student_ID")[SUBJECTS]
filled = original.fillna(original.median())
assert df.set_index("Student_ID")[SUBJECTS].sort_index().equals(filled.sort_index())
assert df.Total.eq(df[SUBJECTS].sum(axis=1)).all()
assert df.Average.eq(df.Total / 5).all() and df.Total.is_monotonic_decreasing
assert df.Result.eq("Pass").sum() == 492
assert summary["at_risk"] == ((df.Average < 40) | (df.Attendance_Pct < 65)).sum() == 49
assert df.Study_Hours_Outlier.sum() == df.Statistics_Outlier.sum() == 7
assert calculate_grade(40) == "E" and calculate_grade(40, pass_mark=50) == "F"
assert average(60, 80) == 70
assert summary["duplicates_removed"] == 10
assert sum(summary["missing_after"].values()) == 0
assert df.Total.le(500).all() and df[SUBJECTS].min().min() >= 0
assert df.Grade.tolist() == [calculate_grade(x) for x in df.Average]
assert df.At_Risk.eq((df.Average < 40) | (df.Attendance_Pct < 65)).all()
assert pd.read_csv(OUT / "at_risk.csv").Student_ID.tolist() == df.loc[df.At_Risk, "Student_ID"].tolist()
assert pd.read_csv(OUT / "top_10.csv").Student_ID.tolist() == df.Student_ID.head(10).tolist()
for group in summary["groups"].values():
    assert sum(row["size"] for row in group.values()) == 500
for name in ["dashboard.png", "project_report.png", "outliers.png"]:
    assert (OUT / name).read_bytes().startswith(b"\x89PNG")
print("All checks passed.")
