from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
csv_path = base_dir / "data" / "games.csv"

df = pd.read_csv(csv_path, usecols=["AppID", "Name", "Reviews"], nrows=30000)
non_empty = df["Reviews"].dropna()

print("Liczba niepustych wierszy w Reviews:", len(non_empty))
print(non_empty.head(5).to_string())
pd.set_option("display.max_colwidth", None)
for idx, text in non_empty.head(5).items():
    print(f"[{idx}] {text}")