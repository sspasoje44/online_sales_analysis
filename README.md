# Online Sales Analysis

A small Python project for managing an online shop inventory and a customer cart.

## Classes

- **Product** (`product.py`): stores `name`, `price` and `quantity`. Methods: `display_info()` prints product details, `update_quantity()` changes the stock quantity.
- **ProductManager** (`product_manager.py`): keeps a list of all available products. Methods: `add_product()`, `remove_product(name)`, `display_products()` and `total_inventory_value()`.
- **Cart** (`cart.py`): keeps the products chosen by a customer in `cart_items`. Methods: `add_product()`, `total_price()` and `display_cart()`.

## Features

- Adding and removing products by name
- Showing all products and the total inventory value
- Putting products in a cart and calculating the amount to pay

## Running

Run `python main.py`. The script creates a `ProductManager`, adds sample products, puts three random products in a `Cart` and prints the cart contents with the total price.

## Notes

`config.json` (API keys and other private data) and screenshots are ignored by Git through `.gitignore`.