from pr2.rental import available, close, rent
from pr2.storage import load, save


def main() -> None:
    try:
        items = {x["id"]: x for x in load("equipment.json")}
        clients = {x["id"]: x["name"] for x in load("clients.json")}
        rows = load("rentals.json")
    except (OSError, ValueError, KeyError) as error:
        print("Ошибка загрузки данных:", error)
        return

    while True:
        print("1. Каталог  2. Выдать  3. Вернуть  4. Аренды  0. Выход")
        choice = input("Выбор: ")
        try:
            if choice == "1":
                for key, item in items.items():
                    print(key, item["name"], "есть:", available(item, rows))
            elif choice == "2":
                item = items[int(input("Код оборудования: "))]
                for key, name in clients.items():
                    print(key, name)
                client = int(input("Код клиента: "))
                if client not in clients:
                    print("Клиент не найден.")
                    continue
                total = rent(rows, item, client, int(input("Количество: ")),
                             input("С (ГГГГ-ММ-ДД): "), input("До: "))
                print("Стоимость:", total, "руб.")
            elif choice == "3":
                if not close(rows, int(input("Номер аренды: "))):
                    print("Активная аренда не найдена.")
            elif choice == "4":
                for row in rows:
                    print(row["id"], clients[row["client_id"]],
                          items[row["equipment_id"]]["name"], row["end_date"],
                          "закрыта" if row["is_closed"] else "активна")
            elif choice == "0":
                save("rentals.json", rows)
                return
        except (ValueError, KeyError):
            print("Проверьте код, количество и даты аренды.")
        except OSError as error:
            print("Не удалось сохранить данные:", error)


if __name__ == "__main__":
    main()
