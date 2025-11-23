from controller import Controller
from model import Contact, ContactNotFound


def find(controller: Controller):
    name = input("Введите имя: ")
    try:
        contact = controller.find_contact(name)
    except ContactNotFound as e:
        print(e.message)
        return
    print(contact)


def create(controller: Controller):
    name = str(input("Введите имя: "))
    try:
        controller.find_contact(name)
        print("Контакт с таким именем существует")
        return
    except ContactNotFound:
        pass

    phone = input("Введите телефон: ")
    note = input("Введите заметку: ")
    controller.create_contact(name, phone, note)
    print("Контакт успешно сохранен")


def update(controller: Controller):
    name = input("Введите имя: ")
    try:
        controller.find_contact(name)
    except ContactNotFound as e:
        print(e.message)
        return
    phone = input("Измените номер телефона: ")
    note = input("Введите заметку: ")
    controller.update_contact(name, phone, note)


def delete(controller: Controller):
    name = input("Введите имя: ")
    try:
        controller.find_contact(name)
    except ContactNotFound as e:
        print(e.message)
        return
    controller.delete_contact(name)
    print(f"Контакт {name} успешно удалён")


def show(controller: Controller):
    contacts: list[Contact] = controller.list_contacts()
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


def menu(controller: Controller):
    command = ask_for_command()
    while command != "6":
        if command == "1":
            show(controller)
        elif command == "2":
            find(controller)
        elif command == "3":
            create(controller)
        elif command == "4":
            update(controller)
        elif command == "5":
            delete(controller)
        else:
            print(f"Неизвестная команда: {command}")
        command = ask_for_command()
