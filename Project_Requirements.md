# Project: Student Performance Analyzer

## Student Level
Beginner to lower-intermediate capstone. Students must have completed: Python basics through OOP, NumPy, Pandas, Matplotlib, EDA and basic statistics. No machine learning needed.

## Prerequisites
- Python: variables, loops, functions, lambda, map/filter, exceptions, file handling, CSV/JSON, modules, OOP
- NumPy: arrays, shape, reshape, broadcasting, statistical operations
- Pandas: read_csv, selection, filtering, sorting, groupby, merge/concat, missing values, duplicates, type conversion
- Matplotlib: line, bar, scatter, histogram, box, pie, subplots
- Statistics: mean, median, mode, variance, std, percentiles, correlation, covariance

## Software
Python 3.9+, Jupyter Notebook or VS Code. Install packages: `pip install -r requirements.txt`

## Files
- student_performance.csv: 510 rows, 16 columns (Student_ID, Name, Gender, Department, Section, Attendance_Pct, Study_Hours_Per_Week, Internet_Access, Parental_Education, Extracurricular, Math, Python, Statistics, DBMS, English, Exam_Date)
- department_info.csv: Department, HOD, Block (use for merge)

Known data issues to fix: 10 duplicate rows, missing values, inconsistent Gender text, study-hours outliers, extreme Statistics marks, Exam_Date stored as text (dd-mm-yyyy).

## Tasks
**Part 1: Python core**
- Menu-driven program (student lookup by ID, toppers, count by department) using input/output, if/elif/else, while, break/continue
- 5 sample records as list of dictionaries; use tuples and sets
- String methods on names: strip, title, split, slicing
- List/set/dict comprehensions (marks > 75, unique departments, {ID: total})

**Part 2: Functions and OOP**
- calculate_grade(marks, pass_mark=40) with default and keyword arguments
- average(*marks) using *args; lambda with map() and filter()
- Student class with constructor and private _marks; TopperStudent inherits and overrides get_remark() (polymorphism)

**Part 3: Files and exceptions**
- Read CSV with try/except/else/finally (missing file, bad values)
- Write cleaned CSV and export summary as JSON
- Split code into loader.py, analysis.py, charts.py

**Part 4: NumPy**
- Convert 5 subject columns to a 2D array; print shape and dimensions
- Reshape; mean/max/min by axis
- Broadcasting: add 5 grace marks (cap at 100)

**Part 5: Pandas**
- head, tail, info, describe
- Remove duplicates, fix Gender, handle missing values, convert Exam_Date to datetime
- Create Total, Average, Grade, Result columns
- Top 10 students; groupby Department, Section, Gender; merge with department_info.csv

**Part 6: EDA and statistics**
- Shape, dtypes, unique counts
- Missing value report before and after cleaning
- Outlier detection using IQR and box plots
- Distribution of Average marks
- Correlation and covariance: Study Hours, Attendance, Average
- Mean, median, mode, variance, std, percentiles (25/50/75/90)

**Part 7: Matplotlib dashboard (2x3 subplots)**
- Bar: average marks by department
- Histogram: distribution of Average
- Scatter: Study Hours vs Average
- Box plot: marks by subject
- Pie: grade distribution
- Line: average marks by exam date

## Deliverables
1. Notebook or .py modules
2. cleaned_students.csv and summary.json
3. Dashboard image
4. One-page report with 5 insights, e.g. attendance vs marks, best department, weakest subject, internet access effect, at-risk students (average < 40 or attendance < 65%)

## Grading (100 marks)
| Area | Marks |
|---|---|
| Python core, functions, OOP | 25 |
| File handling and exceptions | 10 |
| NumPy | 10 |
| Pandas cleaning and analysis | 20 |
| EDA and statistics | 15 |
| Visualizations | 15 |
| Insights and presentation | 5 |

## Timeline (2 weeks)
- Days 1-3: Parts 1-3
- Days 4-5: Parts 4-5
- Days 6-8: Part 6
- Days 9-10: Part 7 and report

## Differentiation
- Core path (weaker students): Parts 1, 5, 7
- Extension (stronger students): predict Pass/Fail using correlation findings
