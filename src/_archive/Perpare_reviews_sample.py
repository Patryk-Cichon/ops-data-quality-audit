from pathlib import Path
import pandas as pd


def get_marketing_mismatch_sample(
    csv_path: Path,
    nrows: int | None = 30000,
    min_reviews: int = 100,
    top_n: int = 15,
) -> pd.DataFrame:
    cols = ["AppID", "Name", "Reviews", "Positive", "Negative"]
    df = pd.read_csv(csv_path, usecols=cols, nrows=nrows)

    # Usuwamy puste Reviews i liczymy metryki bez łańcuchowego przypisywania
    df = df.dropna(subset=["Reviews"]).copy()
    reviews_clean = df["Reviews"].astype(str).str.strip()
    df = df.loc[reviews_clean != ""].copy()
    df["Reviews"] = reviews_clean.loc[df.index]

    positive = pd.to_numeric(df["Positive"], errors="coerce").fillna(0)
    negative = pd.to_numeric(df["Negative"], errors="coerce").fillna(0)
    total_reviews = positive + negative

    df = df.assign(
        Positive=positive,
        Negative=negative,
        total_reviews=total_reviews,
    )
    df = df.loc[df["total_reviews"] >= min_reviews].copy()

    df = df.assign(
        player_pos_ratio=df["Positive"] / df["total_reviews"],
        reviews_preview=df["Reviews"].str.slice(0, 120),
    )

    sample = df.sort_values(by="player_pos_ratio", ascending=True).head(top_n)
    return sample[
        [
            "AppID",
            "Name",
            "Positive",
            "Negative",
            "total_reviews",
            "player_pos_ratio",
            "reviews_preview",
            "Reviews",
        ]
    ]
def main() -> None:
    base_dir = Path(__file__).resolve().parents[2]
    csv_path = base_dir / "data" / "games.csv"

    sample = get_marketing_mismatch_sample(csv_path, nrows=30000, min_reviews=100, top_n=15)

    for _, row in sample.iterrows():
        pct = row["player_pos_ratio"] * 100
        print(
            f"[{row['AppID']}] {row['Name']} | Pos: {row['Positive']}, Neg: {row['Negative']} "
            f"({pct:.1f}%) | Cytat: {row['reviews_preview']}..."
        )


if __name__ == "__main__":
    main()