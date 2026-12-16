from typing import List

from models import (
    Client,
    Equipment,
    Rental,
    close_rental,
    create_rental,
    filter_by_category,
    find_client_by_id,
    find_equipment,
    find_equipment_by_id,
    show_availability,
    show_clients,
    show_equipment,
    show_rentals,
)
from storage import (
    load_clients,
    load_equipment,
    load_rentals,
    save_clients,
    save_equipment,
    save_rentals,
)

EQUIPMENT_FILE = "data/equipment.json"
CLIENTS_FILE = "data/clients.json"
RENTALS_FILE = "data/rentals.json"


def input_int(message: str) -> int:
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Нужно ввести целое число.")


def create_new_rental(
    rentals: List[Rental],
    items: List[Equipment],
    clients: List[Client],
) -> None:
    equipment_id = input_int("ID оборудования: ")
    equipment = find_equipment_by_id(items, equipment_id)
    if equipment is None:
        print("Оборудование не найдено.")
        return

    client_id = input_int("ID клиента: ")
    client = find_client_by_id(clients, client_id)
    if client is None:
        print("Клиент не найден.")
        return

    quantity = input_int("Количество: ")
    start_date = input("Дата начала (ГГГГ-ММ-ДД): ")
    end_date = input("Дата окончания (ГГГГ-ММ-ДД): ")

    rental = create_rental(
        rentals, equipment, client, quantity, start_date, end_date,
    )
    if rental is None:
        print("Проверьте даты и количество свободного снаряжения.")
        return
    print("Аренда оформлена:", rental)


def show_menu() -> None:
    """Вывести список команд."""
    print()
    print("1 - каталог и наличие")
    print("2 - оборудование по категории")
    print("3 - поиск оборудования по названию")
    print("4 - список клиентов")
    print("5 - оформить аренду")
    print("6 - закрыть аренду")
    print("7 - список аренд")
    print("0 - выход")


def main() -> None:
    """Загрузить данные, выполнить операции и сохранить результат."""
    try:
        items = load_equipment(EQUIPMENT_FILE)
        clients = load_clients(CLIENTS_FILE)
        rentals = load_rentals(RENTALS_FILE, items, clients)
    except (OSError, ValueError, KeyError) as error:
        print("Ошибка загрузки:", error)
        return

    print("Сервис аренды туристического оборудования")

    while True:
        show_menu()
        choice = input("Выбор: ")
        if choice == "1":
            show_availability(rentals, items)
        elif choice == "2":
            category = input("Категория: ")
            show_equipment(filter_by_category(items, category))
        elif choice == "3":
            query = input("Название: ")
            show_equipment(find_equipment(items, query))
        elif choice == "4":
            show_clients(clients)
        elif choice == "5":
            create_new_rental(rentals, items, clients)
        elif choice == "6":
            rental_id = input_int("ID аренды: ")
            if close_rental(rentals, rental_id):
                print("Аренда закрыта.")
            else:
                print("Активная аренда с таким ID не найдена.")
        elif choice == "7":
            show_rentals(rentals)
        elif choice == "0":
            break
        else:
            print("Неизвестная команда.")

    save_equipment(EQUIPMENT_FILE, items)
    save_clients(CLIENTS_FILE, clients)
    save_rentals(RENTALS_FILE, rentals)
    print("Данные сохранены. До свидания!")


if __name__ == "__main__":
    main()
