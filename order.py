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