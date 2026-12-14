#!/usr/bin/env python3

import math
import random

ADULT_AGE = 18
RETIREMENT_AGE_DEFAULT = 65
MONTHS_IN_YEAR = 12


class Person:
    """Базовый класс человека"""

    def __init__(self, name: str, gender: str, age: int):
        """
        Конструктор класса Person

        :param name: str - имя человека
        :param gender: str - пол человека ('мужской' или 'женский')
        :param age: int - возраст человека
        :raises ValueError: если данные некорректны
        """
        self._name = ""
        self._gender = ""
        self._age = 0

        if type(name) is not str or not name.strip():
            raise ValueError("Имя должно быть непустой строкой!")

        if gender not in ("мужской", "женский"):
            raise ValueError("Некорректно указан пол!")

        if type(age) is bool or type(age) is not int or age < 0:
            raise ValueError("Возраст должен быть неотрицательным целым числом!")

        self._name = name.strip()
        self._gender = gender
        self._age = age

    @property
    def name(self):
        """
        Возвращает имя человека

        :return: str - имя
        """
        return self._name

    @property
    def gender(self):
        """
        Возвращает пол человека

        :return: str - пол
        """
        return self._gender

    @property
    def age(self):
        """
        Возвращает возраст человека

        :return: int - возраст
        """
        return self._age

    @classmethod
    def from_data(cls, name: str, gender: str, age: int) -> 'Person':
        """
        Создание объекта через переданные данные

        :param name: str - имя
        :param gender: str - пол
        :param age: int - возраст
        :return: Person - новый объект
        """
        return cls(name, gender, age)

    def info(self):
        """
        Вывод информации о человеке

        :return: str - форматированная строка с данными
        """
        return (
            f"Имя: {self.name}\n"
            f"Пол: {self.gender}\n"
            f"Возраст: {self.age}"
        )

    def is_adult(self):
        """
        Проверка совершеннолетия

        :return: bool - True, если возраст >= 18
        """
        return self.age >= ADULT_AGE


class Employee(Person):
    """
    Класс сотрудника, наследуемый от Person
    """

    def __init__(self, name: str, gender: str, age: int, position: str, salary: float, expenses: float):
        """
        Конструктор класса Employee

        :param name: str - имя сотрудника
        :param gender: str - пол сотрудника
        :param age: int - возраст сотрудника
        :param position: str - должность
        :param salary: float - зарплата
        :param expenses: float - ежемесячные расходы
        """
        super().__init__(name, gender, age)

        if type(position) is not str or not position.strip():
            raise ValueError("Должность должна быть непустой строкой!")

        self._position = position.strip()
        self._salary = self._check_money(salary)
        self._expenses = self._check_money(expenses)

    @staticmethod
    def _check_money(value: float):
        """
        Проверка денежного значения

        :param value: float|int - проверяемая сумма
        :return: float - проверенное значение
        :raises TypeError: если значение не число
        :raises ValueError: если значение отрицательное или бесконечное
        """
        if type(value) is bool or type(value) not in (int, float):
            raise TypeError("Значение должно быть числом!")

        if not math.isfinite(value) or value < 0:
            raise ValueError("Значение должно быть неотрицательным конечным числом!")

        return float(value)

    @property
    def position(self):
        """
        Возвращает должность

        :return: str - название должности
        """
        return self._position

    @property
    def salary(self):
        """
        Возвращает зарплату

        :return: float -— размер зарплаты
        """
        return self._salary

    @property
    def expenses(self):
        """
        Возвращает ежемесячные расходы

        :return: float - размер расходов
        """
        return self._expenses

    @property
    def is_alive(self):
        """
        Проверка, хватает ли зарплаты на расходы

        :return: bool - True, если зарплата >= расходов
        """
        return self.salary >= self.expenses

    def info(self):
        """
        Вывод информации о сотруднике

        :return: str — расширенная информация о сотруднике
        """
        status = "Жив" if self.is_alive else "Мёртв"
        return (
            f"{super().info()}\n"
            f"Должность: {self.position}\n"
            f"Зарплата: {self.salary}\n"
            f"Ежемесячные расходы: {self.expenses}\n"
            f"Состояние: {status}"
        )

    def work(self):
        """
        Общее действие сотрудника

        :return: str — описание работы
        """
        return f"{self.name} выполняет свою работу"

    def income_for_months(self, months: int):
        """
        Расчёт дохода за указанное количество месяцев

        :param months: int — количество месяцев
        :return: float — суммарный доход
        :raises ValueError: если месяцев < 0
        """
        if type(months) is bool or type(months) is not int or months < 0:
            raise ValueError("Количество месяцев должно быть неотрицательным целым числом!")

        if not self.is_alive:
            return 0.0

        return self.salary * months

    def savings_until_retirement(self, retirement_age: int = RETIREMENT_AGE_DEFAULT):
        """
        Расчёт накоплений до выхода на пенсию

        :param retirement_age: int - возраст выхода на пенсию (по умолчанию 65)
        :return: float - сумма накоплений
        :raises TypeError: если возраст не int
        :raises ValueError: если возраст меньше текущего
        """

        if type(retirement_age) is bool or type(retirement_age) is not int:
            raise TypeError("Возраст выхода на пенсию должен быть целым числом!")

        if retirement_age < self.age:
            raise ValueError("Возраст выхода на пенсию не может быть меньше текущего!")

        if not self.is_alive:
            return 0.0

        months_left = (retirement_age - self.age) * MONTHS_IN_YEAR
        return (self.salary - self.expenses) * months_left


class Manager(Employee):
    """
    Класс менеджера
    """

    def __init__(self, name: str, gender: str, age: int, salary: float, expenses: float):
        """
        Конструктор класса Manager

        :param name: str - имя менеджера
        :param gender: str - пол менеджера
        :param age: int - возраст менеджера
        :param salary: float - зарплата
        :param expenses: float - расходы
        """
        super().__init__(name, gender, age, "Менеджер", salary, expenses)
        self._subordinates = []

    @property
    def subordinates(self):
        """
        Возвращает копию списка подчинённых

        :return: list[Employee] - список подчинённых
        """
        return self._subordinates.copy()

    def add_subordinate(self, employee: Employee):
        """
        Добавление подчинённого

        :param employee: Employee - сотрудник для добавления
        :raises TypeError: если передан не Employee
        """
        if type(employee) is not Employee and not issubclass(type(employee), Employee):
            raise TypeError("Подчинённый должен быть сотрудником!")
        self._subordinates.append(employee)

    def remove_subordinate(self, employee: Employee):
        """
        Удаление подчинённого

        :param employee: Employee - сотрудник для удаления
        """
        if employee in self._subordinates:
            self._subordinates.remove(employee)

    def hold_meeting(self):
        """
        Проведение собрания с подчинёнными

        :return: str - результат собрания
        """
        if not self._subordinates:
            return f"{self.name} проводит собрание, но подчинённых пока нет"

        return (
            f"{self.name} проводит собрание "
            f"Количество участников: {len(self._subordinates)}"
        )

    def work(self):
        """
        Переопределение метода work для менеджера

        :return: str - описание работы менеджера
        """
        return self.hold_meeting()

    def info(self):
        """
        Информация о менеджере

        :return: str - расширенная информация
        """
        return (
            f"{super().info()}\n"
            f"Количество подчинённых: {len(self._subordinates)}"
        )


class Developer(Employee):
    """Класс разработчика"""

    def __init__(self, name: str, gender: str, age: int, salary: float, expenses: float, languages: list):
        """
        Конструктор класса Developer

        :param name: str - имя разработчика
        :param gender: str - пол разработчика
        :param age: int - возраст разработчика
        :param salary: float - зарплата
        :param expenses: float - расходы
        :param languages: list[str] - список языков программирования
        :raises ValueError: если список языков пуст или некорректен
        """
        super().__init__(name, gender, age, "Разработчик", salary, expenses)

        if type(languages) is not list or not languages:
            raise ValueError("Необходимо указать непустой список языков программирования!")

        for lang in languages:
            if type(lang) is not str or not lang.strip():
                raise ValueError("Все языки должны быть непустыми строками!")

        self._languages = languages.copy()

    @property
    def languages(self):
        """
        Возвращает копию списка языков

        :return: list[str] - языки программирования
        """
        return self._languages.copy()

    def write_code(self):
        """
        Написание кода на случайном языке

        :return: str - описание действия
        """
        language = random.choice(self._languages)
        return f"{self.name} пишет код на языке {language}."

    def work(self) -> str:
        """
        Переопределение метода work для разработчика

        :return: str - описание работы
        """
        return self.write_code()

    def info(self):
        """
        Информация о разработчике

        :return: str - расширенная информация.
        """
        langs = ", ".join(self._languages)
        return (
            f"{super().info()}\n"
            f"Языки программирования: {langs}"
        )


class Designer(Employee):
    """Класс дизайнера"""

    def __init__(self, name: str, gender: str, age: int, salary: float, expenses: float, tools: list):
        """
        Конструктор класса Designer

        :param name: str - имя дизайнера
        :param gender: str - пол дизайнера
        :param age: int - возраст дизайнера
        :param salary: float - зарплата
        :param expenses: float - расходы
        :param tools: list[str] - список инструментов
        :raises ValueError: если список инструментов пуст или некорректен
        """
        super().__init__(name, gender, age, "Дизайнер", salary, expenses)

        if type(tools) is not list or not tools:
            raise ValueError("Необходимо указать непустой список инструментов!")

        for tool in tools:
            if type(tool) is not str or not tool.strip():
                raise ValueError("Все инструменты должны быть непустыми строками!")

        self._tools = tools.copy()

    @property
    def tools(self):
        """
        Возвращает копию списка инструментов

        :return: list[str] - инструменты дизайнера
        """
        return self._tools.copy()

    def create_layout(self):
        """
        Создание макета с помощью случайного инструмента

        :return: str - описание действия
        """
        tool = random.choice(self._tools)
        return f"{self.name} создаёт макет с помощью {tool}."

    def work(self):
        """
        Переопределение метода work для дизайнера

        :return: str - описание работы
        """
        return self.create_layout()

    def info(self):
        """
        Информация о дизайнере

        :return: str - расширенная информация
        """
        tools_str = ", ".join(self._tools)
        return (
            f"{super().info()}\n"
            f"Инструменты: {tools_str}"
        )


if __name__ == "__main__":
    # Создание человека через classmethod
    person = Person.from_data("Анна", "женский", 21)

    print("Информация о человеке:")
    print(person.info())
    print("Совершеннолетний:", person.is_adult())

    print("\nСоздание новых сотрудников:")

    manager = Manager("Павел", "мужской", 40, 150000, 50000)

    developer = Developer(
        "Евгений", "мужской", 30,
        190000, 60000,
        ["Python", "Java", "C++"]
    )

    designer = Designer(
        "Елена", "женский", 27,
        100000, 35000,
        ["Figma", "Photoshop", "Illustrator"]
    )

    manager.add_subordinate(developer)
    manager.add_subordinate(designer)

    print("\nСписок подчинённых менеджера:")
    for emp in manager.subordinates:
        print(f"- {emp.name}")

    manager.remove_subordinate(designer)

    print("\nПосле удаления подчинённого:")
    for emp in manager.subordinates:
        print(f"- {emp.name}")

    # Полиморфизм
    employees = [manager, developer, designer]

    print("\nИнформация о сотрудниках:")
    print("-" * 30)
    for emp in employees:
        print(emp.info())
        print("-" * 30)

    print("\nДействия сотрудников:")
    for emp in employees:
        print(emp.work())

    print("\nДоход за год:")
    for emp in employees:
        income = emp.income_for_months(MONTHS_IN_YEAR)
        print(f"{emp.name}: {income}")

    print("\nНакопления до пенсии:")
    for emp in employees:
        savings = emp.savings_until_retirement()
        print(f"{emp.name}: {savings}")

    # Проверка ситуации, когда расходы больше зарплаты
    print("\nПроверка расходов (бедный сотрудник):")
    poor_employee = Employee("Валера", "мужской", 35, "Сотрудник", 30000, 50000)
    print(poor_employee.info())
    print(f"Доход за 12 месяцев: {poor_employee.income_for_months(MONTHS_IN_YEAR)}")
    print(f"Накопления: {poor_employee.savings_until_retirement()}")

