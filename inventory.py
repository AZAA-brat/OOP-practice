from product import Product

class Inventory:
    def __init__(self):
        self._products = {}

    def add(self, product):
        if not isinstance(product, Product):
            raise TypeError("not a product")
        key = (product.name, product.size)
        if key in self._products:
            raise ValueError("product exists")
        self._products[key] = product

    def __len__(self):
        return f"{len(self._products)}"

    def __contains__(self, product):
        return (product.name, product.size) in self._products

    def __iter__(self):
        return iter(self._products.values())

    def __getitem__(self, product):
        return self._products[product]