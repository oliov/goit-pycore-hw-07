from collections import UserDict
import re
from datetime import datetime, timedelta


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

    def __repr__(self):  # helps while debuging (print values instead memory addresses)
        return str(self.value)


class Name(Field):
    # реалізація класу
    pass


class Phone(Field):
    def __init__(self, value):
        # regex checks input number is exactly 10 digits
        if re.fullmatch(r'\d{10}', value):
            super().__init__(value)
        else:
            raise ValueError("Phone number must be 10 digits")


class Birthday(Field):
    def __init__(self, value):
        try:
            __date = datetime.strptime(value, "%d.%m.%Y").date()
            super().__init__(__date)
            
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
    def __str__(self):
        return str(self.value)

    def __repr__(self):  # helps while debuging (print values instead memory addresses)
        return str(self.value) 


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone: str):
        self.phones.append(Phone(phone))

    def edit_phone(self, old_phone, new_phone):
        for phone in self.phones:
            if str(phone) == old_phone:
                phone.value = new_phone

    def find_phone(self, query):
        for phone in self.phones:
            if str(phone) == query:
                return query
    
    def add_birthday(self, date):
        self.birthday = Birthday(date)

    # реалізація класу

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    def __repr__(self):
        return str((self.name, self.phones))


class AddressBook(UserDict):
    def __init__(self):
        super().__init__()

    def add_record(self, record):
        self.data[str(record.name)] = record

    def find(self, query):
        for name, record in self.data.items():
            if str(name) == query:
                return record

    def delete(self, name):
        del self.data[name]
    

    def get_upcoming_birthdays(self) -> list:
        try: 
            upcoming_congratulations = [] # keeps congratulations date
            for key, value in self.data.items(): 

                today = datetime.today().date() # keeps today date

                # takes date from input, replaces year and saves it 
                upcoming = value.birthday.value.replace(year=today.year)

                saturday = upcoming.weekday() == 5 # does upcoming date is saturday?
                sunday = upcoming.weekday() == 6 #  sunday?

                # checks if date is in 7 days range
                if today <= upcoming <= today + timedelta(days=6): 
                    if saturday:
                        upcoming += timedelta(days=2) # shift congrats date by 2 days 
                    if sunday:
                        upcoming += timedelta(days=1) #shifts on 1 day 

                    #saves date in resulting list
                    upcoming_congratulations.append({'name': str(value.name), 'congratulation_date': upcoming.strftime('%d.%m.%Y')}) 

            return upcoming_congratulations 

        except Exception as err_msg: # catches errors
            print(err_msg) 



# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")
john_record.add_birthday("5.11.1995")
# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

# Видалення запису Jane
book.delete("Jane")



#users = [
#    {"name": "John Doe", "birthday": "1985.10.18"},
#    {"name": "Jane Smith", "birthday": "1990.10.12"}
#]
#
#
#upcoming_congratulations = get_upcoming_birthdays(users)
print(book.get_upcoming_birthdays())
