phone_book = {
    "Аня": "+7 (912) 345-67-89",
    "Борис": "+7 (900) 111-22-33",
    "Вера": "+7 (903) 555-44-66",
    "Глеб": "+7 (925) 777-88-99"
}
while True:
    print("\nМеню:")
    print("1 - Показать все контакты")
    print("2 - Добавить контакт")
    print("3 - Удалить контакт")
    print("4 - Выйти")

    choice = input("Выберите действие (1-4): ")

    if choice == "1":
        print("\nВаши контакты:")
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")

    elif choice == "2":
        name = input("Введите имя контакта: ")
        if name in phone_book:
            print(f"Контакт с именем '{name}' уже есть в телефонной книге.")
        else:
            phone = input("Введите номер телефона: ")
            phone_book[name] = phone
            print(f"Контакт '{name}' успешно добавлен.")

    elif choice == "3":
        name = input("Введите имя контакта для удаления: ")
        if name in phone_book:
            del phone_book[name]
            print(f"Контакт '{name}' удалён.")
        else:
            print("Такого контакта не существует.")

    elif choice == "4":
        print("До свидания!")
        exit()

    else:
        print("Нет такого пункта меню. Введите число от 1 до 4.")
