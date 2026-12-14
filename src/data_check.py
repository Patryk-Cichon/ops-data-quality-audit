from pathlib import Path
import pandas as pd

def load_sample_data(csv_path: Path, nrows: int = 30000) -> pd.DataFrame:
    """Wczytuje próbkę danych z pliku CSV."""
    return pd.read_csv(csv_path, nrows=nrows)

def check_release_dates(df: pd.DataFrame) -> pd.DataFrame:
    """Sprawdza braki i nieparsowalne wartości w kolumnie 'Release date'."""
    raw_release = df["Release date"]

    # Czy pole jest puste lub zawiera same spacje
    is_blank = raw_release.isna() | raw_release.astype(str).str.strip().eq("")

    # Próba zamiany na datę; błędne wpisy dostają NaT
    parsed_dates = pd.to_datetime(raw_release, errors="coerce")

    # Nieparsowalne tam, gdzie coś wpisano, ale nie wyszła poprawna data
    unparseable = (~is_blank) & parsed_dates.isna()

    print(f"Puste 'Release date': {is_blank.sum()}")
    print(f"Nieparsowalne 'Release date' (niepuste, ale NaT): {unparseable.sum()}")

    problematic = df[is_blank | unparseable].copy()
    return problematic

def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "games.csv"

    df = load_sample_data(csv_path, nrows=30000)
    print(f"Wczytano wierszy: {len(df)}\n")

    bad_rows = check_release_dates(df)

    if len(bad_rows) > 0:
        print("\nPrzykłady problematycznych wierszy (max 10):")
        print(bad_rows[["AppID", "Name", "Release date"]].head(10))


if __name__ == "__main__":
    main()