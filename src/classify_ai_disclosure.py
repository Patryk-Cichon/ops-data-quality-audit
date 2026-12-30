from pathlib import Path
import pandas as pd


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    ai_csv = root / "data" / "derived" / "ai_games.csv"

    df = pd.read_csv(ai_csv, usecols=["AI disclosure"])
    text = df["AI disclosure"].fillna("").astype(str).str.strip()

    empty = int(text.eq("").sum())
    filled = int(text.ne("").sum())

    print(f"Razem w ai_games.csv: {len(df)}")
    print(f"Z opisem:             {filled}")
    print(f"Bez opisu (puste):    {empty}")


from pathlib import Path
import pandas as pd

CATEGORIES = {
    "art_visuals": r"art|artwork|visual|sprite|texture|illustration|concept|image|background|portrait|logo|poster|interface",
    "text_story": r"story|script|dialogue|narrative|text|writing|translation|lore|quest|locali[sz]ation",
    "audio_voice": r"voice|audio|music|sound|sfx|dub",
    "promo_marketing": r"promo|marketing|trailer|store|capsule|advert",
    "code_dev": r"code|programming|script|shader|procedural|tool",
    "assets_3d_ui": r"asset|model|mesh|icon|ui|menu|hud"

}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    ai_csv = root / "data" / "derived" / "ai_games.csv"

    df = pd.read_csv(ai_csv, usecols=["AI disclosure"])
    text = df["AI disclosure"].fillna("").astype(str).str.lower()

    counts = {}
    matched_any = pd.Series(False, index=df.index)

    for name, pattern in CATEGORIES.items():
        mask = text.str.contains(pattern, regex=True, na=False)
        counts[name] = int(mask.sum())
        matched_any = matched_any | mask

    counts["other"] = int((~matched_any).sum())

    print(f"Rekordów: {len(df)}")
    for k, v in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        pct = v / len(df) * 100 if len(df) else 0
        print(f"{k:16s}: {v:6d} ({pct:.1f}%)")

    code_mask = text.str.contains(CATEGORIES["code_dev"], regex=True, na=False)
    other_mask = ~matched_any

    print("\n--- Przykłady z code_dev (5) ---")
    for sample in df.loc[code_mask, "AI disclosure"].sample(min(5, code_mask.sum()), random_state=42):
        print("-", str(sample)[:180].replace("\n", " "))

    print("\n--- Przykłady z other (5) ---")
    for sample in df.loc[other_mask, "AI disclosure"].sample(min(5, other_mask.sum()), random_state=42):
        print("-", str(sample)[:180].replace("\n", " "))

if __name__ == "__main__":
    main()