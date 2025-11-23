class ContactNotFound(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class Contact:
    def __init__(self, name: str, phone: str, note: str):
        self.name = name
        self.phone = phone
        self.note = note

    def __str__(self):
        return f'{self.name} {self.phone} {self.note}'


class PhoneBook:
    def __init__(self):
        self.contacts: list[Contact] = []

    def find_contact(self, name: str) -> Contact | None:
        """ Найти контакт по полю name среди всего списка contacts """
        for contact in self.contacts:
            if contact.name == name:
                return contact
        raise ContactNotFound(f"Контакт {name} не найден.")

    def create_contact(self, name: str, phone: str, note: str):
        """ Создать запись контакта, состоящего из 3х полей: name, phone, note. """
        contact = Contact(name, phone, note)
        self.contacts.append(contact)

    def delete_contact(self, name: str):
        """ Удалить контакт из списка contacts. Поиск происходит по полю name."""
        for contact in self.contacts:
            if contact.name == name:
                self.contacts.remove(contact)

    def update_contact(self, name: str, phone: str, note: str):
        """ Обновить поля phone, note у контакта. Поиск происходит по полю name. """
        for contact in self.contacts:
            if contact.name == name:
                if phone != "":
                    contact.phone = phone
                if note != "":
                    contact.note = note

