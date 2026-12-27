from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "students_full_missing_2000.csv"
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
print("Размер таблицы", df.shape)

def audit(frame):
    profile = pd.DataFrame({"empty": frame.isna().sum(),
                            "unique": frame.nunique(), "type": frame.dtypes.astype(str)})
    profile["empty_pct"] = (100 * profile["empty"] / len(frame)).round(2)
    return profile.sort_values("empty", ascending=False)

before = audit(df)
duplicates = df.duplicated().sum()
clean = df.drop_duplicates().copy()
if "record_id" in clean:
    conflicts = int(clean.record_id.duplicated(keep=False).sum())
else:
    conflicts = "Нет ключа"

# Невозможный возраст помечаем как пропуск, сохраняя остальные поля.
age = pd.to_numeric(clean.age, errors="coerce")
bad = clean.age.notna() & ~age.between(0, 120)
clean["age"] = age.mask(bad)
bad_target = (~clean.target.isin([0, 1])).sum()
after = audit(clean)
print(after)
assert len(clean) + duplicates == len(df)
assert after["empty"].sum() == clean.isna().sum().sum()

tables = {"before": before, "after": after}
metrics = {"Строки": len(df), "Пропуски": int(before["empty"].sum()), "Дубли": int(duplicates),
           "Конфликтующие строки": conflicts, "Возраст на проверку": int(bad.sum()),
           "Пропуски после": int(after["empty"].sum()), "Ошибки цели": int(bad_target)}


import json
out = ROOT / "reports"
out.mkdir(exist_ok=True)
for name, table in tables.items():
    table.to_csv(out / (name + ".csv"), encoding="utf-8-sig")
result = {}
for key, value in metrics.items():
    if hasattr(value, "item"):
        value = value.item()
    result[key] = round(value, 3) if isinstance(value, float) else value
(out / "metrics.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
print(result)
