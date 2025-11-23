from controller import PhoneBookNotFound
from view import menu

if __name__ == "__main__":
    try:
        menu()
    except PhoneBookNotFound as e:
        print(e.message)