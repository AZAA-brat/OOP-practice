from cart import Cart

class Order:
    def __init__(self, cart):
        if not isinstance(cart, Cart):
            raise TypeError("not a cart")
        if not cart:
            raise ValueError("cart is empty")
        self._order = tuple(
            (product.name, product.size, product.price, quantity) for product, quantity in cart)
        
    @property
    def total(self):
        return sum(price * quantity for _, _, price, quantity in self._order)

    def __str__(self):
        receipt = []
        for name, size, price, quantity in self._order:
            receipt.append(f"Item {name}: {size} size - {price}$ x {quantity}")
        receipt.append(f"Total: {self.total}$")
        return "\n".join(receipt)

    def __repr__(self):
        return f"Order(items={len(self._order)}, total={self.total})"