#!/usr/bin/env python3

TRUCK_TARIFF_RATE = 17


class Transport:
    """
    Основной класс транспортных объектов
    """
    def __init__(self, speed, capacity):
        """
        Конструктор класса

        :param speed: int  
        :param capacity: int 
        """
        self._speed = 0            
        self._capacity = 0
        
        self.speed = speed
        self.capacity = capacity

    @property
    def speed(self):
        """
        Возвращает скорость транспорта.
        :return: int — текущая скорость.
        """
        return self._speed
    
    @speed.setter
    def speed(self, value):
        """
        Устанавливает скорость транспорта.
        :param value: int — значение скорости (неотрицательное).
        :raises ValueError: если скорость отрицательная.
        """
        if value < 0:
           raise ValueError('В нашей вселенной отрицательной скорости не бывает!')
        self._speed = value
        
    @property
    def capacity(self):
        """
        Возвращает вместимость транспорта.
        :return: int — текущая вместимость.
        """
        return self._capacity
        
    @capacity.setter
    def capacity(self, value):
        """
        Устанавливает вместимость транспорта.
        :param value: int — значение вместимости (неотрицательное).
        :raises ValueError: если вместимость отрицательная.
        """
        if value < 0:
            raise ValueError('С призраками что ли едешь?')
        self._capacity = value

    def __str__(self):
        """
        Возвращает строку с основными характеристиками
        """
        return f'Скорость: {self.speed} км/ч, вместимость: {self.capacity}'

    def high_speed(self, value):
        """
        метод возвращает True если есть превышение скорости
        :param value: значение скорости передаваемое методу 
        :return: bool 
        """
        return self.speed > value

    @classmethod
    def from_dict(cls, data):
        """
        Классовый метод создающий новый объект этого класса из словаря

        :param data: словарь с данными для нового объекта
        :return: cls object
        """
        return cls(data.get('speed'), data.get('capacity'))


class Bus(Transport):
    """
    Класс автобуса наследуемый от Transport
    """
    def __init__(self, speed, capacity, marshrut=None):
        """
        Базовый конструктор
        """
        super().__init__(speed, capacity)
        if marshrut is not None:
            self._marshr = tuple(marshrut)
        
    
    def make_marshrut(self, *items):
        """
        Метод позволяющий создавать маршрут автобуса из списка
        """   
        if items:
            self._marshr = items
        else:
            self._marshr = ()

    @property
    def marshrut(self):
        """
        Возвращает маршрут автобуса.
        :return: tuple — кортеж с названиями остановок.
        """
        return self._marshr
        
    @marshrut.setter
    def marshrut(self, value):
        """
        Устанавка нового маршрута
        """
        if type(value) is not tuple:
            raise TypeError("Маршрут должен быть кортежем")
        self._marshrut = value

    def transport_type(self):
        """
        Возвращает тип транспорта.
        :return: str — название типа ('Автобус').
        """
        return "Автобус"    

class Truck(Transport):
    """
    Класс грузовика наследуемый от Transport
    """
    
    def __init__(self, speed, capacity, load_capacity):
        super().__init__(speed, capacity)
        self._load_capacity = load_capacity

    def calculate_cost(self, distance):
        """
        Расчет стоимости перевозки: расстояние * грузоподъемность * тариф
        """
        return distance * self._load_capacity * TRUCK_TARIFF_RATE

    def transport_type(self):
        return "Грузовик"

class Taxi(Transport):
    """
    Класс такси наследуемый от Transport
    """
    
    def __init__(self, speed, capacity, tarif):
        super().__init__(speed, capacity)
        self.tarif = tarif

    @property
    def tarif(self):
        """
        Возвращает тариф такси.
        :return: int/float — тариф за километр.
        """
        return self._tarif

    @tarif.setter
    def tarif(self, value):
        """
        Устанавливает тариф такси.
        :param value: int/float — тариф (неотрицательный).
        :raises TypeError: если значение не число.
        :raises ValueError: если тариф отрицательный.
        """
        if type(value) != int and type(value) != float:
            raise TypeError('Тариф должен быть числом!')
        if value < 0:
            raise ValueError('Тариф не может быть отрицательным!')
        self._tarif = value


    def trip_cost(self, distance):
        """
        Расчет стоимости поездки: расстояние * тариф
        """
        if distance < 0:
            raise ValueError('Расстояние не может быть отрицательным!')
        return distance * self.tarif
        
    @classmethod
    def from_dict(cls, data):
        """
        Создаёт объект такси из словаря.

        :param data: Словарь с характеристиками такси
        :return: Новый объект такси
        """
        return cls(data.get('speed'), data.get('capacity'), data.get('tarif'))

    def transport_type(self):
        return "Такси"
    
if __name__ == "__main__":

    # 1. Создание через конструктор
    bus = Bus(60, 50, ("Центр", "Вокзал", "Порт"))
    truck = Truck(80, 2, 5)
    taxi = Taxi(90, 4, 25)

    # 2. Создание через классовый метод (из словаря)
    data = {"speed": 100, "capacity": 1, "tarif": 25}
    new_taxi = Taxi.from_dict(data)
    print(new_taxi) 

    # 3. Попытка задать недопустимую скорость (ошибка!)
    try:
        bad_bus = Bus(-10, 50)
    except ValueError as e:
        print(f"Ошибка: {e}")

    # 4. Вызов метода без создания объекта (классовый метод)
    obj = Transport.from_dict({"speed": 50, "capacity": 10})

    # 5. Полиморфный вызов 
    vehicles = [bus, truck, taxi]
    for v in vehicles:
        print(f'\nТип транспорта: {v.transport_type()}')
        print(v)
