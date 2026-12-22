menu_title = "-Financial Manager-"
total_income = 0  # Общая сумма доходов
total_expenses = 0  # Общая сумма расходов

while True:
    print(menu_title.center(30))
    print("Выберите действие:")
    print()
    print("доход  - добавить доход")
    print("расход - добавить расход")
    print("баланс - посмотреть баланс")
    print("выход  - завершить программу")
    print()

    command = input("Введите команду: ").strip().casefold()

    if command == "выход":
        break

    if command == "баланс":
        balance = total_income - total_expenses  # Текущий баланс
        formatted_balance = f"{balance:,.2f}".replace(",", " ")
        print(f"Текущий баланс: {formatted_balance}")
        continue

    if command != "доход" and command != "расход":
        print("Неизвестная команда")
        continue

    while True:
        # Сумма текущей операции
        amount = float(input("Введите число больше 0: ").replace(",", "."))
        if amount > 0:
            break

    formatted_amount = f"{amount:,.2f}".replace(",", " ")

    if command == "доход":
        total_income += amount
        print(f"Доход добавлен: {formatted_amount}")
    elif command == "расход":
        total_expenses += amount
        print(f"Расход добавлен: {formatted_amount}")
