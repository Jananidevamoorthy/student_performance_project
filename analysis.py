"""Scoring, beginner Python exercises and descriptive statistics."""
import numpy as np
from loader import SUBJECTS, HOURS, ATT, OUT


def calculate_grade(marks, pass_mark=40):
    if marks < pass_mark:
        return "F"
    for limit, grade in [(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")]:
        if marks >= limit:
            return grade
    return "E"


def average(*marks):
    if not marks:
        raise ValueError("Supply at least one mark")
    return sum(marks) / len(marks)


class Student:
    def __init__(self, name, marks):
        self.name = name
        self._marks = tuple(marks)

    def get_remark(self):
        return "Pass" if average(*self._marks) >= 40 else "Needs support"


class TopperStudent(Student):
    def get_remark(self):
        return "Top 10 student"


def score(df):
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Average"] = df.Total / len(SUBJECTS)
    df["Grade"] = df.Average.apply(calculate_grade, pass_mark=40)
    df["Result"] = np.where(df.Average >= 40, "Pass", "Fail")
    df["At_Risk"] = (df.Average < 40) | (df[ATT] < 65)
    return df.sort_values(["Total", "Student_ID"], ascending=[False, True]).reset_index(drop=True)


def exercises(df):
    samples = df.head(5).to_dict("records")
    names = list(map(lambda row: row["Name"].strip().title(), samples))
    first_names = [name.split()[0] for name in names]
    print("Five records", samples)
    print("First names", first_names, "Initials", [name[:1] for name in names])
    print("Departments", sorted({d for d in df.Department}))
    print("Sample totals", {r["Student_ID"]: r["Total"] for r in samples})
    marks = [r[s] for r in samples for s in SUBJECTS]
    print("Marks above 75", [m for m in marks if m > 75])
    print("Same using filter", list(filter(lambda m: m > 75, marks)))
    for kind, row in [(TopperStudent, samples[0]), (Student, df.iloc[-1])]:
        person = kind(row["Name"], [row[s] for s in SUBJECTS])
        print(person.name, person.get_remark())

    matrix = df[SUBJECTS].to_numpy(dtype=float)
    print("Shape", matrix.shape, "Dimensions", matrix.ndim)
    print("Reshaped", matrix.reshape(-1, 1).shape)
    for axis, label in enumerate(["Subjects", "Students (first five)"]):
        for fn in [np.mean, np.max, np.min]:
            print(label, fn.__name__, fn(matrix, axis=axis)[:5])
    grace = np.minimum(matrix + 5, 100)
    print("Grace marks demonstration only", grace[:5])


def summarize(raw, df, audit):
    x = df.Average
    metrics = df[[HOURS, ATT, "Average"]]
    stats = dict(mean=x.mean(), median=x.median(), modes=x.mode().tolist(),
                 variance=x.var(), std=x.std(), percentiles=x.quantile([.25,.5,.75,.9]).to_dict())
    groups = {}
    for col in ["Department", "Section", "Gender", "Internet_Access"]:
        table = df.groupby(col).Average.agg(["size", "mean", "min", "max"])
        groups[col] = table.round(3).to_dict("index")
        print(table)
    return dict(raw_shape=list(raw.shape), students=len(df), duplicates_removed=len(raw)-len(df),
                missing_before=raw.isna().sum().to_dict(), missing_after=df.isna().sum().to_dict(),
                outliers=audit, grade_counts=df.Grade.value_counts().to_dict(),
                result_counts=df.Result.value_counts().to_dict(), at_risk=int(df.At_Risk.sum()),
                subject_means=df[SUBJECTS].mean().to_dict(), average_statistics=stats,
                groups=groups, correlation=metrics.corr().to_dict(), covariance=metrics.cov().to_dict(),
                top_10=df.head(10)[["Student_ID","Name","Total","Average"]].to_dict("records"))


def inspect_data(raw, df, summary):
    for label, table in [("Raw", raw), ("Cleaned", df)]:
        print(label, table.shape)
        print(table.head(), table.tail(), sep="\n")
        table.info()
        print(table.describe(), table.nunique(), table.isna().sum(), sep="\n")
    exercises(df)
    print(summary["average_statistics"])
    print(df[[HOURS, ATT, "Average"]].corr())
    print(df[[HOURS, ATT, "Average"]].cov())
