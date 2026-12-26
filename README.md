# Clothing shop menu with OOP, magic method and encapsulation

# Features
- Add product
- Show stock
- Add to cart
- Checkout

### Four classes:
- Product
- Inventory
- Cart
- Order

### Magic methods used
- **__str__:** to show normal name not some object smth
- **__repr__:** Same but for developers
- **__lt__:** Check less than
- **__eq__:** Check whether two values are equal
- **__init__:** Just a magic method
- **__len__:** To count total amount of items
- **__contains__:** Check whether one item in a specific dict
- **__iter__:** Loop `for`
- **__getitem__:** Gets dict item from key
- **__add__:** Adds two values

## Skeleton
```
├── OOP practice/
├── README.md                                       # Description
├── cart.py                                         # Cart flow: add, loop, len, sum
├── inventory.py                                    # Inventory flow: add and checks
├── main.py                                         # Entry point
├── order.py                                        # Orders: total, str and repr
└── product.py                                      # Products: sell, restock
```