"""Проверки для исходного файла AISchool. Запустите после analysis.py."""
import json
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
path = root / "data" / "students_full_missing_2000.csv"
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
out = root / "reports"
m = json.loads((out / "metrics.json").read_text(encoding="utf8"))
t = pd.read_csv(out / "before.csv")
assert df.duplicated().sum() == m["Дубли"] == 0
assert t["empty"].sum() == df.isna().sum().sum() == 1841
assert df.balance.isna().sum() == 223
print("OK")
