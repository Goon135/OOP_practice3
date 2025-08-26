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
    def load(journal, filename):
        with open(filename, 'r') as file:
            journal.entries = file.readlines()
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

class Printable:
    def print_document(self, document):
        raise NotImplementedError

class Scannable:
    def scan_document(self):
        raise NotImplementedError
    
class Faxable:
    def fax_document(self, document):
        raise NotImplementedError

class Copyable:
    def copy_document(self):
        raise NotImplementedError

class SimplePrinter(Printable):
    def print_document(self, document):
        print(f"Printing: {document}")

class SimpleScanner(Scannable):
    def scan_document(self, document):
        print(f'Scanning: {document}')

class SimpleFaxer(Faxable):
    def fax_document(self, document):
        print(f'Faxing: {document}')

class SimpleCopier(Copyable):
    def copy_document(self, document):
        print(f'Copying: {document}')
 
class AllInOnePrinter(Printable, Scannable, Faxable, Copyable):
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
Printer_Ultra.print_document(5)

#Задача 5. Принцип инверсии зависимостей

class Notifier:
    def notify(self):
        pass

class EmailSender(Notifier):
    def notify(self, recipient, message):
        print(f"Отправка email для {recipient}: {message}")

class SMSSender(Notifier):
    def notify(self, phone_number, message):
        print(f"Отправка SMS на номер {phone_number}: {message}")

class NotificationService:
    def __init__(self, service):
        self._service = service
    
    def notify_user(self, user, message):
        self._service.notify(user, message)

sms = SMSSender()
email = EmailSender()

notify_sms = NotificationService(sms)
notify_email = NotificationService(email)

notify_sms.notify_user('+79991992121', 'Привет!!')
notify_email.notify_user('Email@mail.ru', 'Приветики!!!!!')