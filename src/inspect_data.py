from pathlib import Path
import pandas as pd

csv_path = Path(__file__).resolve().parent.parent / "data" / "games.csv"
df = pd.read_csv(csv_path, nrows=10)

print("Liczba kolumn:", len(df.columns))
print("Nazwy kolumn:", list(df.columns))
print("\nTypy danych:")
print(df.dtypes)
print("\nPierwsze 3 wiersze:")
print(df.head(3).T)