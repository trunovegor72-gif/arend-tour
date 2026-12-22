import pytest
from decimal import Decimal

from catalog.models import Equipment as DjangoEquipment
from rentals.models import Rental as DjangoRental

from models import (
    Client,
    Equipment,
    Rental,
    available_count,
    close_rental,
    create_rental,
    filter_by_category,
    find_equipment,
    find_equipment_by_id,
)


def make_equipment() -> Equipment:
    """Подготовить тестовое оборудование."""
    return Equipment(1, "Палатка Trek 2", "Палатки", 450.0, 5)


def make_client() -> Client:
    """Подготовить тестового клиента."""
    return Client(1, "Иванов Иван", "+7 900 123-45-67", "ivan@mail.ru")


def test_equipment_creation():
    """Атрибуты объекта Equipment заполняются конструктором."""
    item = make_equipment()
    assert item.id == 1
    assert item.name == "Палатка Trek 2"
    assert item.category == "Палатки"
    assert item.price_per_day == 450.0
    assert item.total_count == 5


def test_equipment_is_enough_for():
    """Метод проверяет запрошенное количество по складу."""
    item = make_equipment()
    assert item.is_enough_for(3)
    assert not item.is_enough_for(10)
    assert not item.is_enough_for(0)


def test_equipment_str():
    """Строковое представление содержит название и категорию."""
    item = make_equipment()
    assert "Палатка Trek 2" in str(item)
    assert "Палатки" in str(item)


def test_equipment_from_data():
    """Объект создаётся из данных JSON методом класса."""
    data = {
        "id": 2,
        "name": "Рюкзак 80 л",
        "category": "Рюкзаки",
        "price_per_day": 200.0,
        "total_count": 4,
    }
    item = Equipment.from_data(data)
    assert item.id == 2
    assert item.name == "Рюкзак 80 л"
    assert item.total_count == 4


def test_client_creation():
    """Атрибуты объекта Client заполняются конструктором."""
    client = make_client()
    assert client.id == 1
    assert client.name == "Иванов Иван"
    assert client.phone == "+7 900 123-45-67"
    assert client.email == "ivan@mail.ru"


def test_rental_links_objects():
    """Аренда хранит ссылки на объекты, а не идентификаторы."""
    item = make_equipment()
    client = make_client()
    rental = Rental(1, item, client, 2, "2026-09-12", "2026-09-21")
    assert rental.equipment is item
    assert rental.client is client
    assert rental.equipment.name == "Палатка Trek 2"
    assert rental.client.email == "ivan@mail.ru"


def test_rental_days_and_cost_with_discount():
    """С седьмых суток к стоимости применяется скидка."""
    rental = Rental(
        1, make_equipment(), make_client(), 2,
        "2026-09-12", "2026-09-21",
    )
    assert rental.days() == 9
    assert rental.cost() == 7290.0


def test_rental_cost_without_discount():
    """Короткая аренда считается без скидки."""
    rental = Rental(
        1, make_equipment(), make_client(), 2,
        "2026-09-12", "2026-09-15",
    )
    assert rental.days() == 3
    assert rental.cost() == 2700.0


def test_rental_close():
    """Метод close меняет состояние объекта."""
    rental = Rental(
        1, make_equipment(), make_client(), 1,
        "2026-09-12", "2026-09-15",
    )
    assert not rental.is_closed
    assert "активна" in str(rental)
    rental.close()
    assert rental.is_closed
    assert "завершена" in str(rental)


def test_create_rental_checks_free_count():
    """Нельзя оформить аренду, если свободных единиц не хватает."""
    item = make_equipment()
    client = make_client()
    rentals = []
    first = create_rental(
        rentals, item, client, 4, "2026-09-12", "2026-09-15",
    )
    assert first is not None
    assert available_count(rentals, item) == 1
    second = create_rental(
        rentals, item, client, 2, "2026-09-12", "2026-09-15",
    )
    assert second is None
    assert len(rentals) == 1


def test_closed_rental_frees_equipment():
    """Закрытая аренда перестаёт занимать оборудование."""
    item = make_equipment()
    client = make_client()
    rentals = []
    create_rental(rentals, item, client, 5, "2026-09-12", "2026-09-15")
    assert available_count(rentals, item) == 0
    assert close_rental(rentals, 1)
    assert available_count(rentals, item) == 5
    again = create_rental(
        rentals, item, client, 5, "2026-09-12", "2026-09-15",
    )
    assert again is not None
    assert len(rentals) == 2


def test_find_and_filter():
    """Функции работают с коллекцией объектов Equipment."""
    items = [
        Equipment(1, "Палатка Trek 2", "Палатки", 450.0, 5),
        Equipment(2, "Рюкзак 80 л", "Рюкзаки", 200.0, 4),
    ]
    assert len(find_equipment(items, "палатка")) == 1
    assert len(filter_by_category(items, "Рюкзаки")) == 1
    assert find_equipment_by_id(items, 2).name == "Рюкзак 80 л"
    assert find_equipment_by_id(items, 99) is None


def test_invalid_dates():
    rows = []
    for end in ("не дата", "2026-09-11", "2026-09-12"):
        result = create_rental(
            rows, make_equipment(), make_client(), 1, "2026-09-12", end,
        )
        assert result is None
    assert rows == []


@pytest.mark.django_db
def test_django_equipment_and_rental_creation(owner, dates):
    equipment = DjangoEquipment.objects.create(
        name="Палатка",
        slug="tent-test",
        category="Палатки",
        price_per_day=Decimal("500.00"),
        total_count=5,
    )

    rental = DjangoRental.objects.create(
        equipment=equipment,
        owner=owner,
        quantity=2,
        **dates,
    )

    equipment.refresh_from_db()
    rental.refresh_from_db()

    #сохранение объектов
    assert DjangoEquipment.objects.filter(pk=equipment.pk).exists()
    assert DjangoRental.objects.filter(pk=rental.pk).exists()

    assert equipment.name == "Палатка"
    assert equipment.slug == "tent-test"
    assert equipment.category == "Палатки"
    assert equipment.price_per_day == Decimal("500.00")
    assert equipment.total_count == 5
    assert equipment.daily_value == Decimal("2500.00")

    assert rental.quantity == 2
    assert rental.start_date == dates["start_date"]
    assert rental.end_date == dates["end_date"]
    assert rental.status == DjangoRental.Status.ACTIVE

    #связи моделей
    assert rental.equipment == equipment
    assert rental.owner == owner
    assert rental in equipment.rentals.all()

    assert str(equipment) == "Палатка"
