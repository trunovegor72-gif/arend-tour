"""Загрузка и сохранение данных приложения в JSON-файлах."""

import json
from typing import List

from models import (
    Client,
    Equipment,
    Rental,
    find_client_by_id,
    find_equipment_by_id,
)


def read_json(path: str) -> list:
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не найден: {path}")
    except json.JSONDecodeError as error:
        raise ValueError(f"Файл повреждён: {path}") from error


def write_json(path: str, data: list) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_equipment(path: str) -> List[Equipment]:
    items = []
    for data in read_json(path):
        items.append(Equipment.from_data(data))
    return items


def save_equipment(path: str, items: List[Equipment]) -> None:
    data = []
    for item in items:
        data.append({
            "id": item.id,
            "name": item.name,
            "category": item.category,
            "price_per_day": item.price_per_day,
            "total_count": item.total_count,
        })
    write_json(path, data)


def load_clients(path: str) -> List[Client]:
    """Загрузить клиентов и создать объекты Client."""
    clients = []
    for data in read_json(path):
        clients.append(Client.from_data(data))
    return clients


def save_clients(path: str, clients: List[Client]) -> None:
    """Сохранить объекты Client в JSON."""
    data = []
    for client in clients:
        data.append({
            "id": client.id,
            "name": client.name,
            "phone": client.phone,
            "email": client.email,
        })
    write_json(path, data)


def load_rentals(
    path: str,
    items: List[Equipment],
    clients: List[Client],
) -> List[Rental]:
    """Загрузить аренды и связать их с оборудованием и клиентами."""
    rentals = []
    for data in read_json(path):
        equipment = find_equipment_by_id(items, data["equipment_id"])
        client = find_client_by_id(clients, data["client_id"])
        if equipment is None or client is None:
            print("Пропущена аренда", data["id"], "- нет связанных данных")
            continue
        rental = Rental(
            data["id"],
            equipment,
            client,
            data["quantity"],
            data["start_date"],
            data["end_date"],
        )
        rental.is_closed = data["is_closed"]
        rentals.append(rental)
    return rentals


def save_rentals(path: str, rentals: List[Rental]) -> None:
    """Сохранить объекты Rental, заменив ссылки идентификаторами."""
    data = []
    for rental in rentals:
        data.append({
            "id": rental.id,
            "equipment_id": rental.equipment.id,
            "client_id": rental.client.id,
            "quantity": rental.quantity,
            "start_date": rental.start_date,
            "end_date": rental.end_date,
            "is_closed": rental.is_closed,
        })
    write_json(path, data)
