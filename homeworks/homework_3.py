import random
from abc import ABC, abstractmethod


# ============================================
# 1. BankAccount — инкапсуляция
# ============================================

class BankAccount:
    def __init__(self, name, balance, password):
        self.name = name              # публичный
        self._balance = balance       # защищённый
        self.__password = password    # приватный

    def __check_password(self, password):
        return password == self.__password

    def deposit(self, amount, password):
        if not self.__check_password(password):
            return "Неверный пароль!"
        self._balance += amount
        return self._balance

    def withdraw(self, amount, password):
        if not self.__check_password(password):
            return "Неверный пароль!"

        if amount > self._balance:
            return "Недостаточно средств!"

        self._balance -= amount
        return self._balance

    def change_password(self, old_password, new_password):
        if not self.__check_password(old_password):
            return "Старый пароль неверный"
        self.__password = new_password
        return "Пароль изменён"

    def get_balance(self, password):
        if not self.__check_password(password):
            return "Неверный пароль!"
        return self._balance

    # ----- reset pin -----

    def __generate_pin(self):
        return str(random.randint(1000, 9999))

    def reset_pin(self, password):
        if not self.__check_password(password):
            return "Неверный пароль!"
        new_pin = self.__generate_pin()
        self.__password = new_pin
        return new_pin


# ============================================
# 2. NotificationSender + наследники
# ============================================

class NotificationSender(ABC):
    @abstractmethod
    def send(self, message, recipient):
        pass

    @abstractmethod
    def get_service(self):
        pass


class EmailSender(NotificationSender):
    def __init__(self):
        self._service = "Gmail"

    def send(self, message, recipient):
        return f"Email sent to {recipient}"

    def get_service(self):
        return f"Сервис: {self._service}"


class SmsSender(NotificationSender):
    def __init__(self):
        self._service = "Twilio"

    def send(self, message, recipient):
        return f"SMS sent to {recipient}"

    def get_service(self):
        return f"Сервис: {self._service}"


class PushSender(NotificationSender):
    def __init__(self):
        self._service = "Firebase"

    def send(self, message, recipient):
        return f"Push sent to {recipient}"

    def get_service(self):
        return f"Сервис: {self._service}"


# ============================================
# 3. UserAuth — вход и переводы
# ============================================

class UserAuth:
    def __init__(self, username, account: BankAccount, notifier: NotificationSender):
        self.username = username
        self.account = account
        self.notifier = notifier

    def login(self, password):
        check = self.account.get_balance(password)
        if isinstance(check, (int, float)):
            print(self.notifier.send(f"Успешный вход: {self.username}", "system"))
            return True
        return False

    def transfer(self, amount, password, recipient_account: BankAccount):
        # Проверяем пароль
        check = self.account.withdraw(amount, password)
        if isinstance(check, str):  # "Неверный пароль!" или "Недостаточно средств!"
            return check

        # Переводим деньги
        recipient_account._balance += amount

        print(self.notifier.send(f"Перевод {amount} отправлен", "system"))
        print(self.notifier.send(f"Получено {amount} от {self.username}", "system"))

        return f"Перевод успешен. Новый баланс: {self.account._balance}"


# ============================================
#                ТЕСТЫ
# ============================================

if __name__ == "__main__":

    print("=== Тест BankAccount ===")
    john = BankAccount("John", 200, "1234")

    print(john.deposit(50, "1234"))          # 250
    print(john.withdraw(100, "1234"))        # 150
    print(john.get_balance("1234"))          # 150
    print(john.change_password("wrong", "new"))  # Старый пароль неверный
    print(john.change_password("1234", "newpass"))  # Пароль изменён
    new_pin = john.reset_pin("newpass")
    print(new_pin)                           # 5832 (пример)
    print(john.get_balance(new_pin))         # 150

    print("\n=== Тест NotificationSender ===")
    email = EmailSender()
    print(email.send("Привет", "test@mail.ru"))
    print(email.get_service())

    sms = SmsSender()
    print(sms.get_service())

    print("\n=== Тест UserAuth ===")

    john2 = BankAccount("John", 150, "pass")
    alice = BankAccount("Alice", 50, "alice1")

    notifier = SmsSender()
    auth = UserAuth("john_doe", john2, notifier)

    print(auth.login("pass"))
    print(auth.login("pass"))

    result = auth.transfer(70, "pass", alice)
    print(result)
    print("John balance:", john2._balance)
    print("Alice balance:", alice._balance)
