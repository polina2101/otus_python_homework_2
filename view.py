from controller import find_contact, create_contact, update_contact, delete_contact, list_contacts
from model import Contact, ContactNotFound


def find():
    name = input("Введите имя: ")
    try:
        contact = find_contact(name)
    except ContactNotFound as e:
        print(e.message)
        return
    print(contact)


def create():
    name = str(input("Введите имя: "))
    try:
        find_contact(name)
        print("Контакт с таким именем существует")
        return
    except ContactNotFound:
        pass

    phone = input("Введите телефон: ")
    note = input("Введите заметку: ")
    create_contact(name, phone, note)
    print("Контакт успешно сохранен")


def update():
    name = input("Введите имя: ")
    try:
        find_contact(name)
    except ContactNotFound as e:
        print(e.message)
        return
    phone = input("Измените номер телефона: ")
    note = input("Введите заметку: ")
    update_contact(name, phone, note)


def delete():
    name = input("Введите имя: ")
    try:
        find_contact(name)
    except ContactNotFound as e:
        print(e.message)
        return
    delete_contact(name)
    print("Контакт {name} успешно удалён")


def show():
    contacts: list[Contact] = list_contacts()
    for contact in contacts:
        print(contact)


def ask_for_command() -> str:
    command = input(""" 
                Для продолжения введите цифру:
                1 - Показать все контакты
                2 - Найти контакт
                3 - Создать контакт
                4 - Изменить существующий контакт
                5 - Удалить контакт
                6 - Выйти из книги
            """)
    return command


def menu():
    command = ask_for_command()
    while command != "6":
        if command == "1":
            show()
        elif command == "2":
            find()
        elif command == "3":
            create()
        elif command == "4":
            update()
        elif command == "5":
            delete()
        else:
            print(f"Неизвестная команда: {command}")
        command = ask_for_command()
