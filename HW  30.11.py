# task 1
class Product:
    def __init__(self,id,name,price):
        self.id = id
        self.name = name
        self.price = price

class Node:
    def __init__(self,product):
        self.product = product
        self.right = None
        self.left = None

class ProductTree:
    def __init__(self):
        self.root = None
    def add_product(self,product):
        if self.root is None:
            self.root = Node(product)
        else:
            current = self.root
            while True:
                if product.id == current.product.id:
                    print("Такий ID вже існує")
                    break
                elif product.id < current.product.id:
                    if current.left is None:
                        current.left = Node(product)
                        break
                    else:
                        current = current.left

                elif product.id > current.product.id:
                    if current.right is None:
                        current.right = Node(product)
                        break
                    else:
                        current = current.right

    def find_product(self,id):
        if self.root is None:
            return "Товару не знайдено"
        else:
            current = self.root
            while True:
                if id == current.product.id:
                    return current.product
                elif id < current.product.id:
                    if current.left is None:
                        return "Товар не знайдено"
                    else:
                        current = current.left
                elif id > current.product.id:
                    if current.right is None:
                        return "Товар не знайдено"
                    else:
                        current = current.right

    def contains(self, id):
        result = self.find_product(id)
        if isinstance(result, Product):
            return True
        else:
            return False

    def show_products(self):
        if self.root is None:
            print("Каталог порожній")
            return

        def show(current):
            if current is not None:
                show(current.left)
                print(f"ID: {current.product.id}, "
                      f"Name: {current.product.name}, "
                      f"Price: {current.product.price}")
                show(current.right)

        show(self.root)

tree = ProductTree()

tree.add_product(Product(50, "Laptop", 1500))
tree.add_product(Product(25, "Mouse", 25))
tree.add_product(Product(75, "Monitor", 300))
tree.add_product(Product(10, "Cable", 10))
tree.add_product(Product(35, "Keyboard", 50))
tree.add_product(Product(60, "Headphones", 100))

print(tree.find_product(35))
print(tree.contains(50))
print(tree.contains(100))
tree.show_products()










