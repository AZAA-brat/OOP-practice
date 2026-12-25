class Product:
    def __init__(self, name, size, price, stock):
        self.name = name
        self.size = size
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name} ({self.size} - {self.price}$, stock: {self.stock})"

    def __repr__(self):
        return f"Product({self.name!r}, {self.size!r}, {self.price!r}, {self.stock!r}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.size == other.size

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("price can't be negative")
        self._price = value

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            raise ValueError("stock can't be negative")
        self._stock = value

    def restock(self, amount):
        if amount <= 0:
            raise ValueError("Product amount has to be positive")
        self.stock += amount

    def sell(self, value):
        if value > self.stock:
            raise ValueError("You are selling more than stock")
        elif value <= 0:
            raise ValueError("Stock has to be not negative nor 0")
        self.stock -= value