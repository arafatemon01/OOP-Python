class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Shop:
    def __init__(self, name):
        self.name = name
        self.products = []

    def add_product (self, product):
        self.products.append (product)

    def show_product (self):
        print (f"Product available at {self.name}.")

        for product in self.products:
            print (f"{product.name} - {product.price} BDT")

    def buy_product (self, product_name):
        for product in self.products:
            if product.name == product_name:
                print(f"Congratulation. you successfully bought {product.name} ")
                return
    

p1 = Product("Laptop",50000)
p2 = Product ("Mobile",20000)
p3 = Product ("Keyboard",1500)

my_shop = Shop("Emon Electronics")

my_shop.add_product (p1)
my_shop.add_product (p2)
my_shop.add_product (p3)

my_shop.show_product()

my_shop.buy_product("Keyboard")

