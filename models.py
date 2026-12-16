
from datetime import date
from typing import List, Optional


class Equipment:

    def __init__(
        self,
        equipment_id: int,
        name: str,
        category: str,
        price_per_day: float,
        total_count: int,
    ) -> None:
        self.id = equipment_id
        self.name = name
        self.category = category
        self.price_per_day = price_per_day
        self.total_count = total_count

    def is_enough_for(self, quantity: int) -> bool:
        return 0 < quantity <= self.total_count

    @classmethod
    def from_data(cls, data: dict) -> "Equipment":
        return cls(
            data["id"],
            data["name"],
            data["category"],
            data["price_per_day"],
            data["total_count"],
        )

    def __str__(self) -> str:
        return (
            "[" + str(self.id) + "] " + self.name
            + " (" + self.category + "), "
            + str(self.price_per_day) + " руб./сутки, всего "
            + str(self.total_count) + " шт."
        )


class Client:

    def __init__(
        self,
        client_id: int,
        name: str,
        phone: str,
        email: str,
    ) -> None:
        self.id = client_id
        self.name = name
        self.phone = phone
        self.email = email

    @classmethod
    def from_data(cls, data: dict) -> "Client":
        return cls(
            data["id"],
            data["name"],
            data["phone"],
            data["email"],
        )

    def __str__(self) -> str:
        return (
            "[" + str(self.id) + "] " + self.name
            + ", " + self.phone + ", " + self.email
        )


class Rental:

    DISCOUNT_DAYS = 7
    DISCOUNT = 0.1

    def __init__(
        self,
        rental_id: int,
        equipment: Equipment,
        client: Client,
        quantity: int,
        start_date: str,
        end_date: str,
    ) -> None:
        self.id = rental_id
        self.equipment = equipment
        self.client = client
        self.quantity = quantity
        self.start_date = start_date
        self.end_date = end_date
        self.is_closed = False

    def days(self) -> int:
        start = date.fromisoformat(self.start_date)
        end = date.fromisoformat(self.end_date)
        count = (end - start).days
        if count < 1:
            return 1
        return count

    def cost(self) -> float:
        days = self.days()
        total = self.equipment.price_per_day * self.quantity * days
        if days >= self.DISCOUNT_DAYS:
            total = total * (1 - self.DISCOUNT)
        return round(total, 2)

    def close(self) -> None:
        self.is_closed = True

    def __str__(self) -> str:
        if self.is_closed:
            state = "завершена"
        else:
            state = "активна"
        return (
            "[" + str(self.id) + "] " + self.equipment.name
            + " x" + str(self.quantity)
            + ", " + self.client.name
            + ", " + self.start_date + " - " + self.end_date
            + ", " + str(self.cost()) + " руб., " + state
        )


def add_equipment(
    items: List[Equipment],
    equipment_id: int,
    name: str,
    category: str,
    price_per_day: float,
    total_count: int,
) -> Equipment:
    """Создать оборудование и добавить его в коллекцию."""
    item = Equipment(
        equipment_id, name, category, price_per_day, total_count,
    )
    items.append(item)
    return item


def find_equipment(items: List[Equipment], query: str) -> List[Equipment]:
    """Найти оборудование по части названия."""
    result = []
    for item in items:
        if query.lower() in item.name.lower():
            result.append(item)
    return result


def find_equipment_by_id(
    items: List[Equipment],
    equipment_id: int,
) -> Optional[Equipment]:
    """Найти оборудование по идентификатору."""
    for item in items:
        if item.id == equipment_id:
            return item
    return None


def filter_by_category(
    items: List[Equipment],
    category: str,
) -> List[Equipment]:
    """Отобрать оборудование одной категории."""
    result = []
    for item in items:
        if item.category.lower() == category.lower():
            result.append(item)
    return result


def show_equipment(items: List[Equipment]) -> None:
    """Вывести список оборудования."""
    if not items:
        print("Список пуст.")
        return
    for item in items:
        print(item)


def add_client(
    clients: List[Client],
    client_id: int,
    name: str,
    phone: str,
    email: str,
) -> Client:
    """Создать клиента и добавить его в коллекцию."""
    client = Client(client_id, name, phone, email)
    clients.append(client)
    return client


def find_client_by_id(
    clients: List[Client],
    client_id: int,
) -> Optional[Client]:
    """Найти клиента по идентификатору."""
    for client in clients:
        if client.id == client_id:
            return client
    return None


def show_clients(clients: List[Client]) -> None:
    """Вывести список клиентов."""
    if not clients:
        print("Список пуст.")
        return
    for client in clients:
        print(client)


def rented_count(rentals: List[Rental], equipment: Equipment) -> int:
    """Посчитать, сколько единиц сейчас в активной аренде."""
    count = 0
    for rental in rentals:
        if rental.equipment.id == equipment.id and not rental.is_closed:
            count = count + rental.quantity
    return count


def available_count(rentals: List[Rental], equipment: Equipment) -> int:
    """Посчитать, сколько единиц оборудования свободно."""
    return equipment.total_count - rented_count(rentals, equipment)


def show_availability(
    rentals: List[Rental],
    items: List[Equipment],
) -> None:
    """Вывести каталог с количеством свободных единиц."""
    if not items:
        print("Список пуст.")
        return
    for item in items:
        free = available_count(rentals, item)
        print(item, "| свободно:", free, "шт.")


def create_rental(
    rentals: List[Rental],
    equipment: Equipment,
    client: Client,
    quantity: int,
    start_date: str,
    end_date: str,
) -> Optional[Rental]:
    """Оформить аренду, если свободных единиц достаточно."""
    try:
        if date.fromisoformat(end_date) <= date.fromisoformat(start_date):
            return None
    except ValueError:
        return None
    if not equipment.is_enough_for(quantity):
        return None
    if available_count(rentals, equipment) < quantity:
        return None
    rental = Rental(
        max((r.id for r in rentals), default=0) + 1, equipment, client,
        quantity, start_date, end_date,
    )
    rentals.append(rental)
    return rental


def close_rental(rentals: List[Rental], rental_id: int) -> bool:
    """Найти активную аренду и закрыть её."""
    for rental in rentals:
        if rental.id == rental_id and not rental.is_closed:
            rental.close()
            return True
    return False


def show_rentals(rentals: List[Rental]) -> None:
    """Вывести список аренд."""
    if not rentals:
        print("Список пуст.")
        return
    for rental in rentals:
        print(rental)
