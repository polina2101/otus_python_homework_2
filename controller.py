from model import PhoneBook, Contact
import csv
import os


class PhoneBookNotFound(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class FileReader:
    def __init__(self, filepath: str):
        self.filepath = filepath

    def create_book(self) -> PhoneBook:
        """ Считывает CSV-файл с контактами и создаёт объект PhoneBook, заполненный этими контактами. """
        phonebook = PhoneBook()
        with open(self.filepath, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            for i, row in enumerate(reader):
                # пропускаем названия столбцов:
                if i == 0:
                    continue
                name = row[0]
                phone = row[1]
                note = row[2]
                phonebook.create_contact(name, phone, note)
        return phonebook


class FileWriter:
    def __init__(self, phonebook: PhoneBook, filepath: str):
        self.phonebook = phonebook
        self.filepath = filepath

    def write_book(self):
        """ Записывает текущий телефонный справочник в CSV-файл. """
        with open(self.filepath, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "phone", "note"])
            for contact in self.phonebook.contacts:
                writer.writerow([contact.name, contact.phone, contact.note])


class Controller:
    def __init__(self, filepath: str):
        if not os.path.exists(filepath):
            message = f"Книжка {filepath} не найдена."
            raise PhoneBookNotFound(message)
        self.filepath = filepath

    def find_contact(self, name: str) -> Contact | None:
        book = FileReader(self.filepath).create_book()
        contact = book.find_contact(name)
        return contact

    def create_contact(self, name: str, phone: str, note: str):
        book = FileReader(self.filepath).create_book()
        book.create_contact(name, phone, note)
        FileWriter(book, self.filepath).write_book()

    def update_contact(self, name: str, phone: str, note: str):
        book = FileReader(self.filepath).create_book()
        book.update_contact(name, phone, note)
        FileWriter(book, self.filepath).write_book()

    def delete_contact(self, name: str):
        book = FileReader(self.filepath).create_book()
        book.delete_contact(name)
        FileWriter(book, self.filepath).write_book()

    def list_contacts(self) -> list[Contact]:
        book = FileReader(self.filepath).create_book()
        return book.contacts
