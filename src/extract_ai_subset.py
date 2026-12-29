from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
csv_path = root / "data" / "games.csv"
out_path = root / "data" / "derived" / "ai_games.csv"
out_path.parent.mkdir(parents=True, exist_ok=True)

cols = ["AppID", "Name", "Genres", "Positive", "Negative", "Uses AI", "AI disclosure"]

total = 0
ai_true = 0
true_no_desc = 0
desc_no_true = 0
parts = []

for chunk in pd.read_csv(csv_path, usecols=cols, chunksize=50_000, low_memory=False):
    total += len(chunk)

    uses_ai = chunk["Uses AI"].astype(str).str.strip().str.lower().eq("true")
    disclosure = chunk["AI disclosure"].fillna("").astype(str).str.strip()
    has_desc = disclosure.ne("")

    ai_true += int(uses_ai.sum())
    true_no_desc += int((uses_ai & ~has_desc).sum())
    desc_no_true += int((~uses_ai & has_desc).sum())

    mask = uses_ai | has_desc
    if mask.any():
        sub = chunk.loc[mask].copy()
        sub["AI disclosure"] = disclosure.loc[mask]
        parts.append(sub)

ai_df = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=cols)
ai_df.to_csv(out_path, index=False)

print(f"Razem: {total} | Uses AI == True: {ai_true} ({ai_true / total * 100:.2f}%)")
print(f"True bez opisu: {true_no_desc} | Opis bez True: {desc_no_true}")
print(f"Zapisano wierszy do ai_games.csv: {len(ai_df)}")