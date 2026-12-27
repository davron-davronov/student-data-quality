# Data quality audit

[Download ZIP](https://github.com/davron-davronov/student-data-quality/archive/refs/heads/main.zip) · [Dataset](data/students_full_missing_2000.csv) · [Source](data/SOURCE.md)

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Among 2,000 rows, 1,841 cells are missing, including 223 balances. No exact duplicates were found. Without a unique ID, distinct people cannot be counted reliably.

![Overview](reports/chart1.png)

## Run

Extract the ZIP first. The source CSV is included. On Windows with Python 3.10, double-click run.bat. It creates a virtual environment, installs dependencies and runs the analysis and tests. Internet access is required for package installation. Alternatively, from the project directory in a Python 3.10 virtual environment:

```sh
python -m pip install -r requirements.txt
python run.py
```

Results are in reports/. PDF and Excel files are snapshots. To use the optional notebook, install JupyterLab separately.
