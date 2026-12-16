import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def connect():
    db = sqlite3.connect(ROOT / "data" / "arend.sqlite")
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db
