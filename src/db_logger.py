from pathlib import Path
import sqlite3
import pandas as pd

def get_db_connection(db_path: Path) -> sqlite3.Connection:
    """Tworzy połączenie do bazy SQLite i upewnia się, że folder istnieje."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(db_path)

def init_issues_table(conn: sqlite3.Connection) -> None:
    """Tworzy tabelę na wykryte problemy jakości danych, jeśli jeszcze nie istnieje."""
    create_sql = """
    CREATE TABLE IF NOT EXISTS data_quality_issues (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        app_id INTEGER,
        rule_code TEXT NOT NULL,
        severity TEXT NOT NULL,
        column_name TEXT,
        details TEXT
    );
    """
    conn.execute(create_sql)
    conn.commit()
def log_missing_names(conn: sqlite3.Connection, df: pd.DataFrame) -> int:
    """Wyszukuje wiersze z pustym 'Name' i zapisuje je do tabeli w SQLite."""
    missing_mask = df["Name"].isna() | df["Name"].astype(str).str.strip().eq("")
    bad_rows = df[missing_mask]

    rows_to_insert = []
    for _, row in bad_rows.iterrows():
        rows_to_insert.append(
            (
                int(row["AppID"]),
                "missing_name",
                "ERROR",
                "Name",
                f"Brak nazwy gry (Release date: {row['Release date']})",
            )
        )

    insert_sql = """
    INSERT INTO data_quality_issues (app_id, rule_code, severity, column_name, details)
    VALUES (?, ?, ?, ?, ?);
    """
    conn.executemany(insert_sql, rows_to_insert)
    conn.commit()
    return len(rows_to_insert)

def log_reviews_without_playtime(conn: sqlite3.Connection, df: pd.DataFrame, min_reviews: int = 50) -> int:
    """Wyszukuje tytuły z liczbą recenzji >= min_reviews i zerowym średnim czasem gry."""
    total_reviews = df["Positive"] + df["Negative"]
    anomaly_mask = (total_reviews >= min_reviews) & (df["Average playtime forever"] == 0)
    anomaly_rows = df[anomaly_mask]

    rows_to_insert = []
    for _, row in anomaly_rows.iterrows():
        rev_count = int(row["Positive"]) + int(row["Negative"])
        rows_to_insert.append(
            (
                int(row["AppID"]),
                "reviews_without_playtime",
                "WARNING",
                "Average playtime forever",
                f"Recenzje: {rev_count} (Pos: {int(row['Positive'])}, Neg: {int(row['Negative'])}), Avg playtime: 0",
            )
        )

    insert_sql = """
    INSERT INTO data_quality_issues (app_id, rule_code, severity, column_name, details)
    VALUES (?, ?, ?, ?, ?);
    """
    conn.executemany(insert_sql, rows_to_insert)
    conn.commit()
    return len(rows_to_insert)