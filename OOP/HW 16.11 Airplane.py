class Airplane:
    def __init__(self, plane_type, passengers, max_passengers):
        self.plane_type = plane_type
        self.passengers = passengers
        self.max_passengers = max_passengers

    def __eq__(self, other):
        return self.plane_type == other.plane_type

    def __add__(self, other):
        if self.passengers + other > self.max_passengers:
            raise ValueError("Кількість пасажирів перевищує максимальну вмісткість")
        plane3 = Airplane(self.plane_type, self.passengers + other, self.max_passengers)
        return plane3

    def __sub__(self, other):
        if self.passengers - other < 0:
            raise ValueError("Кількість пасажирів не може бути менше 0")
        plane4 = Airplane(self.plane_type, self.passengers - other, self.max_passengers)
        return plane4

    def __iadd__(self, other):
        if self.passengers + other > self.max_passengers:
            raise ValueError("Перевищена максимальна вмісткість літака")
        self.passengers += other
        return self

    def __isub__(self, other):
        if self.passengers - other < 0:
            raise ValueError("Кількість пасажирів не може бути менше 0")
        self.passengers -= other
        return self

    def __gt__(self, other):
        return self.max_passengers > other.max_passengers

    def __lt__(self, other):
        return self.max_passengers < other.max_passengers

    def __le__(self, other):
        return self.max_passengers <= other.max_passengers

    def __ge__(self, other):
        return self.max_passengers >= other.max_passengers


plane1 = Airplane("Boeing 737", 100, 200)
plane2 = Airplane("Airbus A320", 150, 180)

print(plane1 == plane2)

plane3 = plane1 + 20
print(plane3.passengers)

plane4 = plane1 - 50
print(plane4.passengers)

plane1 += 30
print(plane1.passengers)

plane1 -= 20
print(plane1.passengers)

print(plane1 > plane2)
print(plane1 < plane2)
print(plane1 <= plane2)
print(plane1 >= plane2)
