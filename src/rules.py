import pandas as pd
from pathlib import Path
import re


IssueRow = tuple[int | None, str, str, str, str]

base_dir = Path(__file__).resolve().parent.parent
csv_path = base_dir / "data" / "games.csv"

def check_negative_prices(df: pd.DataFrame) -> list[IssueRow]:
    if "Price" not in df.columns:
        return []

    prices = pd.to_numeric(df["Price"], errors="coerce")
    bad_rows = df[prices < 0]

    issues: list[IssueRow] = []
    for _, row in bad_rows.iterrows():
        app_id = int(row["AppID"]) if pd.notna(row.get("AppID")) else None
        issues.append(
            (
                app_id,
                "negative_price",
                "ERROR",
                "Price",
                f"Ujemna cena: {row['Price']}",
            )
        )
    return issues

def check_duplicates(df: pd.DataFrame) -> list[IssueRow]:
    if "AppID" not in df.columns:
        return []
    dup_mask=df["AppID"].notna() &df["AppID"].duplicated(keep=False)
    dup_rows = df[dup_mask]

    issues: list[IssueRow] = []
    for _, row in dup_rows.iterrows():
        app_id = int(row["AppID"]) if pd.notna(row.get("AppID")) else None
        issues.append(
            (
                app_id,
                "duplicate_appid",
                "ERROR",
                "AppID",
                f"Zduplikowany AppID:{app_id}",
            )
        )
    return issues
def HTML_reviews(df: pd.DataFrame) -> list[IssueRow]:
    if "Reviews" not in df.columns:
        return []
    html_pattern=re.compile(r"(&[a-zA-Z0-9#]+;|<[^>]+>)")
    non_empty =df[df["Reviews"].notna()]

    issues: list[IssueRow] = []
    for _, row in non_empty.iterrows():
        text = str(row["Reviews"])
        matches = html_pattern.findall(text)
        if matches:
            app_id=int(row["AppID"]) if pd.notna(row.get("AppID")) else None
            unique_tokens =sorted(set(matches))
            preview = text[:90].replace("\n", " ")
            issues.append(
                (
                    app_id,
                    "dirty_html_in_reviews",
                    "WARNING",
                    "Reviews",
                    f"Wykryto HTML {unique_tokens[:5]} | Fragment: {preview}...",
                )
            )
    return issues

if __name__ == "__main__":
    sample_df = pd.read_csv(csv_path, usecols=["AppID", "Name", "Price","Reviews"], nrows=30000)
    found = check_negative_prices(sample_df)
    print(f"Znaleziono ujemnych cen: {len(found)}")
    found = check_duplicates(sample_df)
    print(f"Znalezione Duplikaty: {len(found)}")
    found = HTML_reviews(sample_df)
    print(f"Błędy HTML {len(found)}")
    for item in found[:10]:
        print(item)

    test_df = pd.DataFrame(
        [
            {"AppID": 1, "Name": "Test", "Price": 0.0, "Reviews": "Great game! 9/10 &ndash; Mag"},
            {"AppID": 2, "Name": "Clean", "Price": 19.99, "Reviews": "Solid gameplay, 8/10"},
        ]
    )
    print("Test na sztucznych danych:", HTML_reviews(test_df))