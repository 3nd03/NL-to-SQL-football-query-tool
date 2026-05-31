import sqlite3
import pandas as pd

DB_PATH = "database.sqlite"


def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def inspect_schema() -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tables = [row[0] for row in cursor.fetchall()]

    for table in tables:
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        print(f"\n{table}")
        for col in columns:
            print(f"  {col[1]} ({col[2]})")

    conn.close()


def run_query(sql: str) -> pd.DataFrame:
    conn = get_connection()
    try:
        return pd.read_sql_query(sql, conn)
    finally:
        conn.close()


if __name__ == "__main__":
    inspect_schema()

    print("\n--- Test Queries ---")
    print(run_query("SELECT * FROM Country LIMIT 5"))
    print(run_query("SELECT * FROM League LIMIT 5"))
    print(run_query("SELECT player_name, birthday, height, weight FROM Player LIMIT 5"))
    print(run_query("SELECT team_long_name, team_short_name FROM Team LIMIT 5"))
