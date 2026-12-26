from product import Product

class Cart:
    def __init__(self):
        self._products = {}

    def add(self, product, quantity):
        if not isinstance(product, Product):
            raise TypeError("not a product")
        if not isinstance(quantity, int):
            raise TypeError("quantity has to be int")
        if quantity <= 0:
            raise ValueError("quantity dont have to be negative nor 0")
        key = (product.name, product.size)
        _, count = self._products.get(key, (None, 0))
        total = count + quantity
        if total > product.stock:
            raise ValueError("total exceeds stock")
        self._products[key] = (product, total)

    def __len__(self):
        return len(self._products)

    @property
    def total_items(self):
        return sum(quantity for _, quantity in self._products.values())

    def __add__(self, other):
        if not isinstance(other, Cart):
            return NotImplemented
        result = Cart()
        for s in (self, other):
            for product, quantity in s._products.values():
                result.add(product, quantity)
        return result

    def __iter__(self):
        return iter(self._products.values())