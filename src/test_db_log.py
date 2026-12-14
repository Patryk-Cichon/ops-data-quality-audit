from pathlib import Path
import pandas as pd

from db_logger import (
    get_db_connection,
    init_issues_table,
    log_missing_names,
    log_reviews_without_playtime,
)


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "games.csv"
    db_path = base_dir / "data" / "audit.db"

    df = pd.read_csv(csv_path, nrows=500)

    conn = get_db_connection(db_path)
    try:
        init_issues_table(conn)
        conn.execute("DELETE FROM data_quality_issues;")
        conn.commit()

        inserted_missing = log_missing_names(conn, df)
        inserted_reviews = log_reviews_without_playtime(conn, df, min_reviews=50)

        print(f"Zapisano missing_name: {inserted_missing}")
        print(f"Zapisano reviews_without_playtime: {inserted_reviews}")

        print("\n--- Podsumowanie w SQL ---")
        summary = conn.execute(
            """
            SELECT rule_code, severity, COUNT(*) AS total
            FROM data_quality_issues
            GROUP BY rule_code, severity
            ORDER BY total DESC;
            """
        ).fetchall()
        for row in summary:
            print(row)

        print("\n--- Przykładowe 5 rekordów ---")
        sample = conn.execute(
            """
            SELECT id, app_id, rule_code, severity, details
            FROM data_quality_issues
            LIMIT 5;
            """
        ).fetchall()
        for record in sample:
            print(record)
    finally:
        conn.close()
if __name__ == "__main__":
    main()