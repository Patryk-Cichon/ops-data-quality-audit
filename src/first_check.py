from logging import critical
from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
csv_path= base_dir / "data"/"games.csv"
df = pd.read_csv(csv_path, nrows=30000)
print(f"Wczytano wierszy: {len(df)}")

critical_cols = ["AppID","Name","Release date"]

for col in critical_cols:
    missing_count= df[col].isna().sum()
    print(f"Kolumna'{col}'->braki (NaN):{missing_count}")

duplicates_count=df["AppID"].duplicated().sum()
print(f"Duplikaty AppID:{duplicates_count}")

negative_price_count =(df["Price"]<0).sum()
print(f"Ujemne ceny(Price<0):{negative_price_count}")

price_mismatch=df[(df["Discount percent"]>0)&(df["Price"]>=df["Initial price"])]
print(f"Podejrzane ceny przy zniżce:{len(price_mismatch)}")

if len(price_mismatch)>0:
    print(price_mismatch[["AppID","Name","Initial price","Price","Discount percent"]].head(5))
text_cols=["Name","Release date","Developers","Publishers","Genres"]
for col in text_cols:
    nan_count= df[col].isna().sum()

    blank_count=df[col].fillna("").astype(str).str.strip().eq("").sum()
    print(f"Kolumna '{col} -> Nan: {nan_count}/ puste: {blank_count}")

missing_name_rows = df[df["Name"].isna()|df["Name"].astype(str).str.strip().eq("")]
print(f"\nLiczba wierszy z pustym Name: {len(missing_name_rows)}")
print(missing_name_rows[["AppID","Name","Release date","Price","Positive","Negative"]].head(5))

