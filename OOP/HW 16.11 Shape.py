import json

class Shape:

    def Show(self):
        print("Геометрическая фигура")

    @staticmethod
    def Save(shapes, filename):
        data = []

        for shape in shapes:
            data.append(shape.to_dict())

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    @staticmethod
    def Load(filename):
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        shapes = []

        for item in data:
            shape_type = item["type"]

            if shape_type == "Square":
                shapes.append(Square(item["x"], item["y"], item["side"]))

            elif shape_type == "Rectangle":
                shapes.append(Rectangle(item["x"], item["y"], item["width"], item["height"]))

            elif shape_type == "Circle":
                shapes.append(Circle(item["center_x"], item["center_y"], item["radius"]))

            elif shape_type == "Ellipse":
                shapes.append(Ellipse(item["x"], item["y"], item["width"], item["height"]))

        return shapes


class Square(Shape):

    def __init__(self, x, y, side):
        self.x = x
        self.y = y
        self.side = side

    def Show(self):
        print(f"Квадрат: координаты ({self.x}, {self.y}), сторона {self.side}")

    def to_dict(self):
        return {
            "type": "Square",
            "x": self.x,
            "y": self.y,
            "side": self.side
        }


class Rectangle(Shape):

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def Show(self):
        print(f"Прямоугольник: координаты ({self.x}, {self.y}), ширина {self.width}, высота {self.height}")

    def to_dict(self):
        return {
            "type": "Rectangle",
            "x": self.x,
            "y": self.y,
            "width": self.width,
            "height": self.height
        }


class Circle(Shape):

    def __init__(self, center_x, center_y, radius):
        self.center_x = center_x
        self.center_y = center_y
        self.radius = radius

    def Show(self):
        print(f"Круг: центр ({self.center_x}, {self.center_y}), радиус {self.radius}")

    def to_dict(self):
        return {
            "type": "Circle",
            "center_x": self.center_x,
            "center_y": self.center_y,
            "radius": self.radius
        }


class Ellipse(Shape):

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def Show(self):
        print(f"Эллипс: координаты ({self.x}, {self.y}), ширина {self.width}, высота {self.height}")

    def to_dict(self):
        return {
            "type": "Ellipse",
            "x": self.x,
            "y": self.y,
            "width": self.width,
            "height": self.height
        }

shapes = [
    Square(10, 20, 5),
    Rectangle(15, 25, 10, 6),
    Circle(30, 40, 8),
    Ellipse(50, 60, 12, 7)
]

Shape.Save(shapes, "shapes.json")

loaded_shapes = Shape.Load("shapes.json")

print("Загруженные фигуры:")

for shape in loaded_shapes:
    shape.Show()
