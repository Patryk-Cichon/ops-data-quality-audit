from pathlib import Path
import pandas as pd
from db_logger import get_db_connection, init_issues_table, log_missing_names


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "games.csv"
    db_path = base_dir / "data" / "audit.db"

    df = pd.read_csv(csv_path, nrows=30000)

    conn = get_db_connection(db_path)
    try:
        init_issues_table(conn)
        inserted = log_missing_names(conn, df)
        print(f"Zapisano nowych wpisów do SQLite: {inserted}")

        cursor = conn.execute("SELECT id, app_id, rule_code, severity, column_name, details FROM data_quality_issues;")
        for record in cursor.fetchall():
            print("Rekord w bazie:", record)
    finally:
        conn.close()


if __name__ == "__main__":
    main()