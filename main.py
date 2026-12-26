from product import Product
from inventory import Inventory
from order import Order
from cart import Cart
inventory = Inventory()
cart = Cart()

while True:
    choice = input("1) Add product  2) Show stock  0) Exit: ")
    if choice == "0":
        break
    elif choice == "1":
        try:
            name = input("Product:").strip()
            size = input("Size:").strip()
            price = float(input("Price:"))
            stock = int(input("In stock:"))
            inventory.add(Product(name, size, price, stock))
        except (ValueError, TypeError) as e:
            print(e)