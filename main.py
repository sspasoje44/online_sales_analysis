import random

from cart import Cart
from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Laptop", 1200.0, 5))
manager.add_product(Product("Mouse", 25.5, 50))
manager.add_product(Product("Keyboard", 60.0, 30))
manager.add_product(Product("Monitor", 300.0, 10))

manager.display_products()
print(f"Total inventory value: {manager.total_inventory_value():.2f}")

cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_product(product)

cart.display_cart()
print(f"Total to pay: {cart.total_price():.2f}")