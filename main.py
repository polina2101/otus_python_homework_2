from controller import PhoneBookNotFound
from view import menu
from controller import Controller


if __name__ == "__main__":
    try:
        controller = Controller("phone_book.csv")
        menu(controller)
    except PhoneBookNotFound as e:
        print(e.message)
