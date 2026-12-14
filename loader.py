"""Read the two source tables and keep a record of cleaning decisions."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]
HOURS = "Study_Hours_Per_Week"
ATT = "Attendance_Pct"
NUMERIC = [ATT, HOURS] + SUBJECTS


def read_csv(path, required, numeric=()):
    try:
        # "None" is an actual extracurricular category.
        df = pd.read_csv(path, keep_default_na=False, na_values=["", "NA", "NaN"])
        missing = set(required) - set(df.columns)
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")
        for col in numeric:
            df[col] = pd.to_numeric(df[col], errors="raise")
        if "Exam_Date" in df:
            df["Exam_Date"] = pd.to_datetime(df["Exam_Date"], format="%d-%m-%Y")
    except FileNotFoundError:
        raise FileNotFoundError(f"Please restore {path}") from None
    except ValueError as error:
        raise ValueError(f"Check {path.name}: {error}") from error
    else:
        print(f"Loaded {len(df)} rows")
        return df
    finally:
        print(f"Finished reading {path.name}")


def load_data():
    columns = "Student_ID Name Gender Department Section Internet_Access Parental_Education Extracurricular Exam_Date".split()
    students = read_csv(ROOT / "data/student_performance.csv", columns + NUMERIC, NUMERIC)
    departments = read_csv(ROOT / "data/department_info.csv", ["Department", "HOD", "Block"])
    return students, departments


def clean(raw, departments):
    df = raw.drop_duplicates().copy()
    if df.Student_ID.duplicated().any() or df.Student_ID.isna().any():
        raise ValueError("Check duplicate or empty IDs")
    df["Gender"] = df.Gender.str.strip().str.title().fillna("Unknown")
    df["Name"] = df.Name.str.strip().str.title()
    df["Parental_Education"] = df.Parental_Education.fillna("Unknown")
    df["Marks_Imputed"] = df[SUBJECTS].isna().any(axis=1)
    df["Attendance_Imputed"] = df[ATT].isna()
    df["Study_Hours_Original"] = df[HOURS].fillna("Missing")

    # Find unusual values before filling missing numbers.
    audit = {}
    for col in NUMERIC:
        x = df[col]
        q1, q3 = x.quantile([.25, .75])
        spread = 1.5 * (q3 - q1)
        low, high = q1 - spread, q3 + spread
        flag = (x < low) | (x > high)
        audit[col] = dict(lower=low, upper=high, count=int(flag.sum()),
                          students=df.loc[flag, "Student_ID"].tolist())
        if col == HOURS:
            df["Study_Hours_Outlier"] = flag
            # Replace impossible hours and cap the rest at the IQR fences.
            x = x.where(x.between(0, 168)).clip(max(0, low), min(168, high))
        elif (x.dropna().between(0, 100) == False).any():
            raise ValueError(f"Invalid range in {col}")
        if col == "Statistics":
            df["Statistics_Outlier"] = flag
        df[col] = x.fillna(x.median()).round(2)

    df = df.merge(departments, how="left", on="Department", validate="many_to_one")
    if df.isna().any().any():
        raise ValueError("Check missing fields and department matches")
    return df, audit
