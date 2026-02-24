from collections import UserDict


class PhoneValidationError(ValueError):
    pass


class RecordNotFoundError(KeyError):
    pass


class PhoneNotFoundError(ValueError):
    pass


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not isinstance(value, str) or len(value) != 10 or not value.isdigit():
            raise PhoneValidationError("Phone number must be 10 digits.")
        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old_phone, new_phone):
        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return
        raise PhoneNotFoundError(f"Phone {old_phone} not found.")

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        if name not in self.data:
            raise RecordNotFoundError(f"Record '{name}' not found.")
        return self.data[name]

    def delete(self, name):
        if name not in self.data:
            raise RecordNotFoundError(f"Record '{name}' not found.")
        del self.data[name]


if __name__ == "__main__":
    book = AddressBook()

    john_record = Record("John")
    try:
        john_record.add_phone("1234567890")
    except PhoneValidationError as e:
        print(f"PhoneValidationError: {e}")

    try:
        john_record.add_phone("5555555555")
    except PhoneValidationError as e:
        print(f"PhoneValidationError: {e}")

    book.add_record(john_record)

    jane_record = Record("Jane")
    try:
        jane_record.add_phone("9876543210")
    except PhoneValidationError as e:
        print(f"PhoneValidationError: {e}")
    book.add_record(jane_record)

    for name, record in book.data.items():
        print(record)

    try:
        john = book.find("John")
    except RecordNotFoundError as e:
        print(f"RecordNotFoundError: {e}")
    else:
        try:
            john.edit_phone("1234567890", "1112223333")
        except PhoneNotFoundError as e:
            print(f"PhoneNotFoundError: {e}")
        else:
            print(john)
            found_phone = john.find_phone("5555555555")
            print(f"{john.name}: {found_phone}")

    try:
        book.delete("Jane")
    except RecordNotFoundError as e:
        print(f"RecordNotFoundError: {e}")

    try:
        bad_record = Record("Bad")
        bad_record.add_phone("12345")
    except PhoneValidationError as e:
        print(f"PhoneValidationError: {e}")

    try:
        book.find("NonExistent")
    except RecordNotFoundError as e:
        print(f"RecordNotFoundError: {e}")

    try:
        john.edit_phone("0000000000", "9999999999")
    except PhoneNotFoundError as e:
        print(f"PhoneNotFoundError: {e}")
