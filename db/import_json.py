import json
from contextlib import closing

from db.database import ROOT, connect


def load(table):
    return json.loads((ROOT / "data" / f"{table}.json").read_text(encoding="utf-8"))


def main():
    with closing(connect()) as db, db:
        db.executescript((ROOT / "sql/schema.sql").read_text(encoding="utf-8"))
        for table in ("equipment", "clients", "rentals"):
            rows = load(table)
            if rows:
                columns = ", ".join(rows[0])
                params = ", ".join(":" + key for key in rows[0])
                db.executemany(
                    f"INSERT OR IGNORE INTO {table} ({columns}) VALUES ({params})", rows
                )
            print(table, db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0])


if __name__ == "__main__":
    main()
