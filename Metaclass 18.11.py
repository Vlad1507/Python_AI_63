# task 1
from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def calculate_bonus(self):
        pass

    def show_info(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print(f"Премия: {self.calculate_bonus()}")


class Programmer(Employee):
    def work(self):
        print(f"{self.name} пишет код.")

    def calculate_bonus(self):
        return self.salary * 0.15


class Designer(Employee):
    def work(self):
        print(f"{self.name} создаёт дизайн.")

    def calculate_bonus(self):
        return self.salary * 0.10


class Manager(Employee):
    def work(self):
        print(f"{self.name} управляет командой.")

    def calculate_bonus(self):
        return self.salary * 0.20


programmer = Programmer("Александр", 50000)
designer = Designer("Мария", 40000)
manager = Manager("Иван", 60000)

employees = [programmer, designer, manager]

for employee in employees:
    print("\n--- Информация о сотруднике ---")
    employee.show_info()
    employee.work()

# task 2


from abc import ABC, ABCMeta


class ValidationMeta(ABCMeta):
    def __new__(mcs, name, bases, namespace):

        if "description" not in namespace:
            namespace["description"] = "Default description"

        errors = []

        if not isinstance(namespace["description"], str):
            errors.append("Атрибут description должен быть строкой")

        for attr_name, attr_value in namespace.items():

            if isinstance(attr_value, (staticmethod, classmethod)):
                method = attr_value.__func__
            else:
                method = attr_value

            if attr_name.startswith("__") and attr_name.endswith("__"):
                continue

            if callable(method) and not attr_name.startswith("do_"):
                errors.append(
                    f"Метод {attr_name} должен начинаться с do_"
                )

        if errors:
            raise ValueError(
                f"Ошибка создания класса {name}: " + "; ".join(errors)
            )

        return super().__new__(mcs, name, bases, namespace)


class ValidatedClass(ABC, metaclass=ValidationMeta):
    pass


try:
    class GoodClass(ValidatedClass):
        description = "Это правильный класс"

        def do_task(self):
            print("Выполняется задача")

    good_object = GoodClass()

    print("GoodClass успешно создан!")
    good_object.do_task()
    print(good_object.description)

except ValueError as error:
    print(error)


try:
    class BadClass(ValidatedClass):
        description = "Это неправильный класс"

        def run_task(self):
            print("Выполняется задача")

    bad_object = BadClass()

except ValueError as error:
    print(error)


try:
    class DefaultDescriptionClass(ValidatedClass):

        def do_something(self):
            print("Работаем!")

    default_object = DefaultDescriptionClass()

    print("DefaultDescriptionClass успешно создан!")
    print(default_object.description)

except ValueError as error:
    print(error)


