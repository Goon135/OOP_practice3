#Задача 1. Исправление кода согласно принципу единственной ответственности (SRP)

class Journal:
    def __init__(self):
        self.entries = []
        self.count = 0
        
    def add_entry(self, text):
        self.count += 1
        self.entries.append(f"{self.count}: {text}")
        return self.count
        
    def remove_entry(self, index):
        del self.entries[index]
        
    def __str__(self):
        return "\n".join(self.entries)
class JournalPersistence:
    @staticmethod
    def save(journal, filename):
        with open(filename, 'w') as file:
            file.write('\n'.join(journal.entries))
    @staticmethod        
    def load(filename):
        journal = Journal()
        with open(filename, 'r') as file:
            journal.entries = file.readlines()
        if journal.entries:
                journal.count = len(journal.entries)
        return journal
    @staticmethod        
    def load_from_web(journal, uri):
        # Здесь был бы код для загрузки из интернета
        pass

#Задача 2. Принцип открытости/закрытости (OCP)


class Customer:
    discount = 0
    def __init__(self, order_total):
        self._order_total = order_total
    def calculate_discount(self):
        return self._order_total * self.discount

class RegularCustomer(Customer):
    discount = 0.05
    def __init__(self, order_total):
        super().__init__(order_total)

class VIPCustomer(Customer):
    discount = 0.15
    def __init__(self, order_total):
        super().__init__(order_total)

class NewCustomer(Customer):
    discount = 0.02
    def __init__(self, order_total):
        super().__init__(order_total)

VIP = VIPCustomer(1000)
print(VIP.calculate_discount())


#Задача 3. Принцип подстановки Лисков (LSP)

class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self._width = width
        self._height = height
        
    def area(self):
        return self._width * self._height

class Square(Shape):
    def __init__(self, size):
        self._size = size

    def area(self):
        return self._size ** 2

rect = Rectangle(2, 5)
sq = Square(4)
print(rect.area(), sq.area())

#Задача 4. Принцип разделения интерфейса (ISP)

from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def print_document(self, document):
        pass

class Scanner(ABC):
    @abstractmethod
    def scan_document(self):
        pass

class FaxMachine(ABC):
    @abstractmethod
    def fax_document(self, document):
        pass

class Copier(ABC):
    @abstractmethod
    def copy_document(self):
        pass

class SimplePrinter(Printer):
    def print_document(self, document):
        print(f"Printing: {document}")

class SimpleScanner(Scanner):
    def scan_document(self, document):
        print(f'Scanning: {document}')

class SimpleFaxer(FaxMachine):
    def fax_document(self, document):
        print(f'Faxing: {document}')

class SimpleCopier(Copier):
    def copy_document(self, document):
        print(f'Copying: {document}')
 
class AllInOnePrinter(Printer, Scanner, FaxMachine, Copier):
    def print_document(self, document):
        print(f"Printing: {document}")

    def scan_document(self, document):
        print(f'Scanning: {document}')

    def fax_document(self, document):
        print(f'Faxing: {document}')

    def copy_document(self, document):
        print(f'Copying: {document}')


Printer = SimplePrinter()
Printer_Ultra = AllInOnePrinter()
Printer.print_document(1)
Printer_Ultra.copy_document(2)
Printer_Ultra.fax_document(3)
Printer_Ultra.print_document(4)
Printer_Ultra.scan_document(5)

#Задача 5. Принцип инверсии зависимостей


# Создаем абстрактный интерфейс для отправки уведомлений
class Notifier(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        pass

# Реализуем конкретные классы уведомлений
class EmailNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        print(f"Отправка email для {recipient}: {message}")

class SMSNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        print(f"Отправка SMS на номер {recipient}: {message}")

class PushNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        print(f"Отправка push-уведомления для {recipient}: {message}")

# Модель пользователя
class User:
    def __init__(self, name, email, phone, preference):
        self.name = name
        self.email = email
        self.phone = phone
        self.contact_preference = preference

# Сервис уведомлений, зависящий от абстракции
class NotificationService:
    def __init__(self, notifiers: dict[str, Notifier]):
        # Зависим от абстракции (интерфейса Notifier), а не от конкретных реализаций
        self.notifiers = notifiers
    
    def notify_user(self, user: User, message: str) -> None:
        # Получаем нужный нотификатор по предпочтению пользователя
        notifier = self.notifiers.get(user.contact_preference)
        if notifier:
            recipient = user.email if user.contact_preference == "email" else user.phone
            notifier.send(recipient, message)
        else:
            print(f"Неизвестный способ уведомления: {user.contact_preference}")
    
    def add_notifier(self, preference: str, notifier: Notifier) -> None:
        """Добавляем новый тип уведомлений без изменения основного кода"""
        self.notifiers[preference] = notifier

email_notifier = EmailNotifier()
sms_notifier = SMSNotifier()
push_notifier = PushNotifier()

notifiers = {
        "email": email_notifier,
        "sms": sms_notifier,
        "push": push_notifier
    }

notification_service = NotificationService(notifiers)

anna = User("Анна", "anna@email.com", "+79161234567", "email")
boris = User("Борис", "boris@email.com", "+79169876543", "sms")
viktoria = User("Виктория", "victoria@email.com", "+79165554433", "push")

users = [anna, boris, viktoria]

message = "Ваш заказ готов к получению!"

for user in users:
        print(f"Уведомление для {user.name} ({user.contact_preference}):")
        notification_service.notify_user(user, message)
        print()
