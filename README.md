# Student Performance Analyzer

## Start in VS Code on Windows

1. Extract the entire ZIP. Open the extracted folder containing main.py and requirements.txt in VS Code.
2. Choose Terminal > New Terminal. Use Python 3.9 or later.
3. Run these commands one at a time.

```powershell
python -m pip install -r requirements.txt
python main.py
```

If Windows uses the Python launcher, replace python with py in both commands.
The program creates output files before showing the menu. Enter 1 and try S1017,
2 for the top ten, 3 for department counts or 4 to exit. Use
`python main.py --batch` to regenerate the files without input.
Run `python check_results.py` after generation to check the supplied dataset.

## Follow the code

- data/ holds both original CSVs. Keep their names and headers unchanged.
- loader.py validates headers, numbers and dates, removes exact duplicates,
  cleans fields and joins department details. Dates become YYYY-MM-DD in the CSV.
- analysis.py calculates scores and statistics. Read output/analysis.txt for
  head, tail, info, describe, unique and missing counts, Python exercises,
  NumPy shape, axis operations, grace marks, groups and matrices.
- charts.py draws dashboard.png, outliers.png and the single-page project_report.png.
- main.py calls these steps and runs the menu. Each run replaces generated outputs.
- output/cleaned_students.csv includes ranks by row order (highest total first).
  top_10.csv breaks ties by ascending ID. at_risk.csv lists students for follow-up.
  summary.json contains descriptive statistics, group summaries, pre-cleaning
  outlier IDs after deduplication, and missing counts before and after processing.

## Decisions for this assignment

Each subject contributes 100 of 500 marks. Average = Total / 5.
The pass rule uses the overall average. Grade lower bounds are A+ 90, A 80,
B 70, C 60, D 50, E 40 and F below 40. The five grace marks are a separate
NumPy exercise and never change grades. At risk means average below 40 OR
attendance below 65%. A student meeting both rules counts once.

Missing gender and parental education become Unknown. None is a valid activity
entry. Numeric gaps use column medians after deduplication. Check Marks_Imputed
and Attendance_Imputed before interpreting individual scores. Outlier fences
are Q1 minus 1.5 times IQR and Q3 plus 1.5 times IQR, where IQR = Q3 - Q1.
Weekly hours outside 0–168 are treated as missing. Remaining hours are capped
at the fences before filling gaps. Original hours are preserved for review.
Valid 0–100 marks, including extreme Statistics scores, are flagged for review
in summary.json and kept. Sample variance, standard deviation and covariance
use n-1. Pearson correlations describe associations and cannot establish causes.
The report text targets the supplied November 2025 cohort. Review its wording
if changing datasets. Share aggregate images when student identities are private.

## View results inside VS Code

Press Ctrl+Shift+E and expand output. Click dashboard.png, project_report.png
or outliers.png. No browser or server is needed. The included PNGs are ready
to view before running Python. To see the plan, open Implementation_Plan.md
and press Ctrl+Shift+V.

## Optional extension

Run `python extension.py` separately. It uses only complete records with
physically possible hours, so it excludes imputed values. It randomly reserves
25% of each outcome group using seed 42, selects the stronger absolute training
correlation with marks and uses the midpoint of the two class medians as
a cutoff. Only the selected input is used to predict a held-out student's
result. Compare prediction_metrics.json with the always-pass baseline.
The very small fail group makes this unsuitable for real student decisions.
The demo leaves official grades and the at-risk list unchanged.
# student_performance_project
Student Performance Analyzer is a software application used to analyze and monitor students' academic performance based on their marks, grades, and attendance. It helps teachers identify students' strengths and weaknesses, track progress, and generate performance reports to improve academic results.
