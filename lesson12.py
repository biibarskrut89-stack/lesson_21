import datetime
import json
import os
import random
import re

FIRST_HOUR_PRICE = 100
NEXT_HOUR_PRICE = 50
DATA_FILE = "parking_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def is_valid_car_number(car_number):
    pattern = r"^[A-Z]{3}[0-9]{3}$"
    return bool(re.match(pattern, car_number))

def generate_ticket_id(tickets):
    while True:
        ticket_id = str(random.randint(100000, 999999))
        if ticket_id not in tickets:
            return ticket_id

def calculate_cost(total_seconds):
    total_hours = total_seconds / 3600

    if total_hours <= 1:
        return FIRST_HOUR_PRICE

    extra_hours = total_hours - 1
    cost = FIRST_HOUR_PRICE + (extra_hours * NEXT_HOUR_PRICE)
    return round(cost)

def format_duration(total_seconds):
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    return f"{hours} ч. {minutes} мин."

def issue_ticket(tickets):
    car_number = input("Введите номер машины: ").strip().upper()

    if not is_valid_car_number(car_number):
        print(
            "\nОшибка: Неверный формат номера машины. Пожалуйста, введите номер в правильном формате."
        )
        return

    for ticket in tickets.values():
        if ticket["car_number"] == car_number and ticket["status"] == "active":
            print(f"\nОшибка: Машина с номером {car_number} уже находится на парковке!")
            return

    ticket_id = generate_ticket_id(tickets)
    entry_time = datetime.datetime.now()
    entry_time_str = entry_time.strftime("%Y-%m-%d %H:%M:%S")

    tickets[ticket_id] = {
        "car_number": car_number,
        "entry_time": entry_time_str,
        "exit_time": None,
        "cost": 0,
        "status": "active",
    }
    save_data(tickets)

    print("\nТалон выдан:")
    print(f"Номер талона: {ticket_id}")
    print(f"Номер машины: {car_number}")
    print(f"Время выдачи: {entry_time_str}")

def return_ticket(tickets):
    ticket_id = input("Введите номер талона: ").strip()

    if ticket_id not in tickets:
        print(
            f"\nОшибка: Талон с номером {ticket_id} не найден. Пожалуйста, проверьте номер и попробуйте снова."
        )
        return

    ticket = tickets[ticket_id]

    if ticket["status"] == "paid":
        print(
            f"\nОшибка: Талон с номером {ticket_id} уже оплачен. Въезд был ранее оплачен, необходимо обратиться к администратору парковки."
        )
        return

    entry_time = datetime.datetime.strptime(ticket["entry_time"], "%Y-%m-%d %H:%M:%S")
    exit_time = datetime.datetime.now()
    exit_time_str = exit_time.strftime("%Y-%m-%d %H:%M:%S")

    duration_seconds = (exit_time - entry_time).total_seconds()
    cost = calculate_cost(duration_seconds)
    duration_str = format_duration(duration_seconds)

    ticket["exit_time"] = exit_time_str
    ticket["cost"] = cost
    ticket["status"] = "paid"
    save_data(tickets)

    print("\nСчет к оплате:")
    print(f"Номер талона: {ticket_id}")
    print(f"Номер машины: {ticket['car_number']}")
    print(f"Время въезда: {ticket['entry_time']}")
    print(f"Время выезда: {exit_time_str}")
    print(f"Продолжительность парковки: {duration_str}")
    print(f"Стоимость парковки: {cost} сом")

def main():
    tickets = load_data()

    while True:
        print("\nВыберите действие:")
        print("1. Выдача талона")
        print("2. Сдача талона")
        print("3. Выход")

        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            issue_ticket(tickets)
        elif choice == "2":
            return_ticket(tickets)
        elif choice == "3":
            print("Завершение работы программы.")
            break
        else:
            print("Ошибка: Неверный пункт меню. Выберите 1, 2 или 3.")

if __name__ == "__main__":
    main()
