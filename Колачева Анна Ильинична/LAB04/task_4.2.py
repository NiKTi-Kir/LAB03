#!/usr/bin/env python3

import math

ZERO_BALANCE = 0
MAX_WITHDRAW_PERCENT = 0.5
TEST_DEPOSIT_AMOUNT = 10000

class BankAccount:
    """Основной класс банковского счёта."""

    def __init__(self, owner: str, balance: float = ZERO_BALANCE) -> None:
        """
        Конструктор банковского счёта.

        :param owner: str — владелец счёта.
        :param balance: float — начальный баланс (по умолчанию 0).
        :raises ValueError: если имя владельца некорректно.
        """
        self._owner = ""
        self._balance = ZERO_BALANCE
        self._history = []

        if type(owner) is not str or not owner.strip():
            raise ValueError("Что за инопланетянин?")

        self._owner = owner.strip()
        self._balance = self._check_money(balance, allow_zero=True)

    @property
    def owner(self) -> str:
        """
        Возвращает владельца счёта.

        :return: str — имя владельца.
        """
        return self._owner

    @property
    def balance(self) -> float:
        """
        Возвращает текущий баланс.

        :return: float — сумма на счёте.
        """
        return self._balance

    @property
    def history(self) -> list:
        """
        Возвращает копию истории операций.

        :return: list[dict] — список транзакций.
        """
        return self.get_history()

    @staticmethod
    def _check_money(value: float, allow_zero: bool = False) -> float:
        """
        Проверяет корректность денежной суммы.

        :param value: float — проверяемая сумма.
        :param allow_zero: bool — разрешать ли ноль.
        :return: float — проверенная сумма.
        :raises TypeError: если значение не число.
        :raises ValueError: если сумма некорректна.
        """

        if type(value) is bool or type(value) not in (int, float):
            raise TypeError("Сумма должна быть числом!")

        if not math.isfinite(value):
            raise ValueError("Сумма должна быть конечным числом!")

        if value < 0 or (not allow_zero and value == 0):
            raise ValueError("Сумма должна быть положительной!")

        return float(value)

    @classmethod
    def create_account(cls, owner: str, balance: float = ZERO_BALANCE) -> 'BankAccount':
        """
        Создаёт новый банковский счёт.

        :param owner: str — владелец счёта.
        :param balance: float — начальный баланс.
        :return: BankAccount — новый объект счёта.
        """
        return cls(owner, balance)

    def get_history(self) -> list:
        """
        Возвращает глубокую копию истории операций.

        :return: list[dict] — список транзакций.
        """
        return [transaction.copy() for transaction in self._history]

    def _save_transaction(self, operation: str, amount: float) -> None:
        """
        Записывает операцию в историю.

        :param operation: str — название операции.
        :param amount: float — сумма операции.
        """
        self._history.append({
            "operation": operation,
            "amount": amount,
            "balance_after": self._balance
        })

    def _increase_balance(self, amount: float, operation: str) -> None:
        """
        Увеличивает баланс и записывает операцию.

        :param amount: float — сумма пополнения.
        :param operation: str — название операции.
        """
        self._balance += amount
        self._save_transaction(operation, amount)

    def _decrease_balance(self, amount: float, operation: str) -> None:
        """
        Уменьшает баланс и записывает операцию.

        :param amount: float — сумма списания.
        :param operation: str — название операции.
        """
        self._balance -= amount
        self._save_transaction(operation, amount)

    def deposit(self, amount: float) -> float:
        """
        Пополняет банковский счёт.

        :param amount: float — сумма пополнения.
        :return: float — новый баланс.
        """
        amount = self._check_money(amount)
        self._increase_balance(amount, "Пополнение")
        return self.balance

    def withdraw(self, amount: float) -> float:
        """
        Снимает деньги с банковского счёта.

        :param amount: float — сумма снятия.
        :return: float — новый баланс.
        :raises ValueError: если недостаточно средств.
        """
        amount = self._check_money(amount)

        if amount > self.balance:
            raise ValueError("Недостаточно средств на счёте!")

        self._decrease_balance(amount, "Снятие")
        return self.balance


class SavingsAccount(BankAccount):
    """Класс сберегательного счёта."""

    def __init__(self, owner: str, balance: float = ZERO_BALANCE, interest_rate: float = ZERO_BALANCE) -> None:
        """
        Конструктор сберегательного счёта.

        :param owner: str — владелец счёта.
        :param balance: float — начальный баланс.
        :param interest_rate: float — процентная ставка.
        """
        super().__init__(owner, balance)
        self._interest_rate = self._check_money(interest_rate, allow_zero=True)

    @property
    def interest_rate(self) -> float:
        """
        Возвращает процентную ставку.

        :return: float — текущая ставка.
        """
        return self._interest_rate

    @classmethod
    def create_account(cls, owner: str, balance: float = ZERO_BALANCE, interest_rate: float = ZERO_BALANCE) -> 'SavingsAccount':
        """
        Создаёт новый сберегательный счёт.

        :param owner: str — владелец счёта.
        :param balance: float — начальный баланс.
        :param interest_rate: float — процентная ставка.
        :return: SavingsAccount — новый объект счёта.
        """
        return cls(owner, balance, interest_rate)

    def add_interest(self) -> float:
        """
        Начисляет проценты на текущий баланс.

        :return: float — размер начисленных процентов.
        """
        interest = self.balance * self.interest_rate / 100

        if interest > 0:
            self._increase_balance(interest, "Начисление процентов")

        return interest

    def withdraw(self, amount: float) -> float:
        """
        Снимает деньги, но не более 50% баланса.

        :param amount: float — сумма снятия.
        :return: float — новый баланс.
        :raises ValueError: если превышен лимит снятия.
        """
        amount = self._check_money(amount)

        if amount > self.balance:
            raise ValueError("Недостаточно средств на счёте!")

        if amount > self.balance * MAX_WITHDRAW_PERCENT:
            raise ValueError("Нельзя снять более 50% баланса!")

        return super().withdraw(amount)


if __name__ == "__main__":
    # 1 Создание банковского счёта
    account = BankAccount.create_account("Анна", 1000)

    # 2 Пополнение и снятие
    account.deposit(500)
    account.withdraw(200)

    print("Баланс обычного счёта:", account.balance)

    # 3 Проверка отрицательной суммы
    try:
        account.deposit(-100)
    except ValueError as e:
        print("Ошибка:", e)

    # 4 Проверка превышения баланса
    try:
        account.withdraw(5000)
    except ValueError as e:
        print("Ошибка:", e)

    # 5 Попытка изменить баланс напрямую
    try:
        account.balance = TEST_DEPOSIT_AMOUNT
    except AttributeError:
        print("Баланс нельзя изменить напрямую!")

    # 6 Создание сберегательного счёта
    savings = SavingsAccount.create_account("Мария", 1000, 5)

    savings.deposit(200)
    savings.withdraw(500)

    # 7 Начисление процентов
    interest = savings.add_interest()
    print("Начислено процентов:", interest)
    print("Баланс сберегательного счёта:", savings.balance)

    # 8 Полиморфный вызов метода снятия
    accounts = [account, savings]

    for acc in accounts:
        print(f"Владелец: {acc.owner}\n")

        try:
            acc.withdraw(400)
            print("Снятие успешно:", acc.balance)
        except ValueError as e:
            print("Ошибка:", e)

    # 9 Вывод истории операций
    print("История обычного счёта:\n")
    for operation in account.get_history():
        print(operation)

    print("История сберегательного счёта:\n")
    for operation in savings.get_history():
        print(operation)
