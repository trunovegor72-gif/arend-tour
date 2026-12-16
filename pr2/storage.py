import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def load(name: str) -> list[dict]:
    with (DATA / name).open(encoding="utf-8") as file:
        return json.load(file)


def save(name: str, rows: list[dict]) -> None:
    with (DATA / name).open("w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=4)
