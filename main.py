import product
from product import Product
from inventory import Inventory
from order import Order
from cart import Cart
inventory = Inventory()
cart = Cart()

while True:
    choice = input("1) Add product\n  2) Show stock\n 3) Add to cart\n 4)Checkout\n 0) Exit: ")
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
    elif choice == "2":
        for product in inventory:
            print(product)
        if not inventory:
            print("no products yet")
    elif choice == "3":
        try:
            name = input("Product:").strip()
            size = input("Size:").strip()
            quantity = int(input("Quantity:"))
            product = inventory[(name, size)]
            cart.add(product, quantity)
        except KeyError:
            print("No such product")
        except (ValueError, TypeError) as e:
            print(e)
    elif choice == "4":
        try:
            order = Order(cart)
            for product, quantity in cart:
                if quantity > product.stock:
                    raise ValueError("exceeding stock")
            for product, quantity in cart:
                product.sell(quantity)
            print(order)
            cart = Cart()
        except ValueError as e:
            print(e)



