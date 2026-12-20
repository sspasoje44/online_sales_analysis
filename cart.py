class Cart:
    def __init__(self):
        self.cart_items = []

    def add_product(self, product):
        self.cart_items.append(product)

    def total_price(self):
        return sum(item.price for item in self.cart_items)

    def display_cart(self):
        if not self.cart_items:
            print("Cart is empty.")
            return
        print("Cart contents:")
        for item in self.cart_items:
            print(f"  - {item.name}: {item.price:.2f}")