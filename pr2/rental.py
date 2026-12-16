from datetime import date


def available(item: dict, rentals: list[dict]) -> int:
    taken = sum(r["quantity"] for r in rentals
                if r["equipment_id"] == item["id"] and not r["is_closed"])
    return item["total_count"] - taken


def cost(price: float, count: int, start: str, end: str) -> float:
    days = (date.fromisoformat(end) - date.fromisoformat(start)).days
    if days <= 0 or count <= 0:
        raise ValueError("Проверьте срок и количество.")
    return round(days * count * price, 2)


def rent(rows: list[dict], item: dict, client: int, count: int,
         start: str, end: str) -> float:
    total = cost(item["price_per_day"], count, start, end)
    if count > available(item, rows):
        raise ValueError("Недостаточно снаряжения.")
    rows.append({
        "id": max((row["id"] for row in rows), default=0) + 1,
        "equipment_id": item["id"], "client_id": client,
        "quantity": count, "start_date": start, "end_date": end,
        "is_closed": False,
    })
    return total


def close(rows: list[dict], number: int) -> bool:
    for row in rows:
        if row["id"] == number and not row["is_closed"]:
            row["is_closed"] = True
            return True
    return False
