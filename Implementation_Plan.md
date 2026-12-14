# Student Performance Analyzer
## Two-week implementation plan

Build a Python program that turns two CSV files into checked student records,
a six-chart dashboard and a one-page report. Each day ends with a result
you can inspect. For the shorter core path, focus on the menu, cleaning,
scoring and dashboard using the supplied helper functions.

### Week 1 · From raw data to student results

| Day | Work through | Check your work |
|---|---|---|
| 1 | Extract into a new folder. Open that folder in VS Code. Install packages using the README. Find the menu loop in main.py and trace each branch. | Enter 1 then S1017. Try an unknown ID, 2, 3 and 4. The menu should recover from an invalid entry. |
| 2 | Read exercises() in analysis.py. Trace five dictionaries, name formatting, slicing and comprehensions. Compare Student and TopperStudent. | Compare the two lists of marks above 75 in analysis.txt. Check that 40 earns E and 39 earns F. |
| 3 | Follow read_csv() in loader.py and the CSV and JSON writes in main.py. Identify when each exception handler runs. | Verify 510 input rows and five department rows. Check that a missing path gives a readable message. |
| 4 | Follow the NumPy example in exercises(). Trace one student's five scores through reshape, axis statistics and the grace calculation. | The cleaned array has shape (500, 5) and two dimensions. Its flattened column has 2,500 entries. A mark of 98 becomes 100 in the demo only. |
| 5 | Trace clean() and score(). Normalize gender, parse dates, handle gaps and unusual values, join departments, then compute totals and ranks. | Confirm 500 unique IDs, populated HOD and Block fields, no remaining gaps and ten rows in top_10.csv. |

### Week 2 · Analysis, presentation and verification

| Day | Work through | Check your work |
|---|---|---|
| 6 | Compare raw and cleaned inspection logs. Review missing counts, IQR fences and before/after box plots. | Find seven study-hour flags and seven Statistics flags. Explain why valid extreme marks remain. |
| 7 | Review summarize(). Compare department, section and gender groups. Read the mean, median, modes, sample variance, standard deviation and four percentiles. | Each grouping accounts for 500 students. Mean average rounds to 60.19. Median equals the 50th percentile. |
| 8 | Read the correlation and covariance matrices. Optionally run extension.py and compare test predictions to always predicting Pass. | Explain why association does not establish cause. Count missed failures and false alarms separately. |
| 9 | Inspect dashboard() in charts.py. Check the bar, histogram, scatter, box, pie and line panels against summary.json and cleaned_students.csv. | Check all six panels, date order, grade counts and chart labels in dashboard.png. |
| 10 | Review the five findings in project_report.png. Run the checks and rehearse the menu demonstration. | Confirm 8 low averages + 46 low attendance − 5 overlapping cases = 49 unique students. Verify the image fits one page. |

### Run and verify

From the folder containing main.py, enter one command at a time in PowerShell.

```powershell
python -m pip install -r requirements.txt
python main.py --batch
python check_results.py
python extension.py
python main.py
```

The last command starts the menu. Enter 4 to exit. In the VS Code Explorer,
expand output and open dashboard.png and project_report.png.

### Submission checklist

- Include the original data, requirements, source modules, README and this plan.
- Include cleaned_students.csv, summary.json, dashboard.png and project_report.png in output.
- Keep analysis.txt, outliers.png, top_10.csv and at_risk.csv as supporting evidence.
- Keep prediction_demo.csv and prediction_metrics.json separate from actual results.
- Share only aggregate images for public demonstrations.
