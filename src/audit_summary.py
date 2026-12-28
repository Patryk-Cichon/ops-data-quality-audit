from pathlib import Path
import sqlite3

project_root = Path(__file__).resolve().parent.parent
db_path = project_root / "data" / "audit.db"

with sqlite3.connect(db_path) as conn:
    cur = conn.cursor()

    total = cur.execute("SELECT COUNT(*) FROM data_quality_issues").fetchone()[0]
    print(f"Łącznie rekordów w data_quality_issues: {total}\n")

    print("Podsumowanie per rule_code i severity:")
    rows = cur.execute(
        """
        SELECT rule_code, severity, column_name, COUNT(*) AS cnt
        FROM data_quality_issues
        GROUP BY rule_code, severity, column_name
        ORDER BY cnt DESC
        """
    ).fetchall()
    for rule_code, severity, column_name, cnt in rows:
        print(f"  - {rule_code} [{severity}] ({column_name}): {cnt}")

    print("\nPrzykłady (po 3 na rule_code):")
    for (rule_code,) in cur.execute("SELECT DISTINCT rule_code FROM data_quality_issues"):
        print(f"\n== {rule_code} ==")
        samples = cur.execute(
            """
            SELECT id, app_id, details
            FROM data_quality_issues
            WHERE rule_code = ?
            ORDER BY id DESC
            LIMIT 3
            """,
            (rule_code,),
        ).fetchall()
        for row_id, app_id, details in samples:
            print(f"  id={row_id} | AppID={app_id} | {details}")