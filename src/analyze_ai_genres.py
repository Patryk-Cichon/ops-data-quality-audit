from collections import Counter
from pathlib import Path
import pandas as pd


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    ai_csv = root / "data" / "derived" / "ai_games.csv"

    df = pd.read_csv(ai_csv, usecols=["Genres"])
    counts: Counter[str] = Counter()

    for raw in df["Genres"].dropna():
        for genre in str(raw).split(","):
            clean = genre.strip()
            if clean:
                counts[clean] += 1

    for genre, cnt in counts.most_common(100):
        print(f"{genre}: {cnt}")


if __name__ == "__main__":
    main()