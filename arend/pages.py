from django.conf import settings

from storage import load_clients, load_equipment, load_rentals


def data():
    folder = settings.BASE_DIR / "data"
    items = load_equipment(folder / "equipment.json")
    clients = load_clients(folder / "clients.json")
    return items, load_rentals(folder / "rentals.json", items, clients)
