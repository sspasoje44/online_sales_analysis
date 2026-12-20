from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Gaming Laptop", 1500.0, 3))
manager.add_product(Product("Wireless Mouse", 30.0, 80))
manager.add_product(Product("Mechanical Keyboard", 90.0, 25))
manager.add_product(Product("Monitor", 300.0, 15))