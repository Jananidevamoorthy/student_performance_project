"""Run python main.py for the menu or python main.py --batch for files only."""
import argparse
import json
from contextlib import redirect_stdout
from loader import load_data, clean, OUT
from analysis import score, summarize, inspect_data
from charts import dashboard, report


def menu(df):
    while True:
        print("\n1. Find student by ID   2. Top 10   3. Department counts   4. Exit")
        choice = input("Enter a number (1-4): ").strip()
        if choice == "1":
            key = input("Student ID (example S1017): ").strip().upper()
            match = df[df.Student_ID == key]
            if match.empty:
                print("Student not found")
                continue
            print(match.iloc[0].to_string())
        elif choice == "2":
            print(df.head(10)[["Student_ID","Name","Department","Total","Average","Grade"]].to_string(index=False))
        elif choice == "3":
            print(df.Department.value_counts().to_string())
        elif choice == "4":
            break
        else:
            print("Please enter 1, 2, 3 or 4.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch", action="store_true", help="Skip interactive menu")
    options = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    raw, departments = load_data()
    cleaned, audit = clean(raw, departments)
    df = score(cleaned)
    with (OUT / "analysis.txt").open("w", encoding="utf-8") as log:
        with redirect_stdout(log):
            summary = summarize(raw, df, audit)
            inspect_data(raw, df, summary)
    df.to_csv(OUT / "cleaned_students.csv", index=False)
    df.head(10).to_csv(OUT / "top_10.csv", index=False)
    df[df.At_Risk].to_csv(OUT / "at_risk.csv", index=False)
    with (OUT / "summary.json").open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2, allow_nan=False)
    dashboard(df, raw)
    report(df)
    print(f"{len(df)} students | Mean {df.Average.mean():.2f} | At risk {df.At_Risk.sum()}")
    print(f"Files saved in {OUT}")
    if not options.batch:
        menu(df)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
    except (EOFError, KeyboardInterrupt):
        print("Menu closed.")
