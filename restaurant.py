"""
restaurant.py

This module defines the Restaurant class, which contains the core
business logic of the system: managing the menu, creating orders,
adding items to orders, and closing/paying orders.

It uses FileManager (from file_manager.py) to load and save data,
and MenuItem / Order (from models.py) to represent the data itself.
"""

from models import MenuItem, Order
from file_manager import FileManager


class ItemNotAvailableError(Exception):
    """Raised when a customer tries to order a menu item that doesn't
    exist or is currently unavailable."""
    pass


class Restaurant:
    """Represents the restaurant as a whole: its menu and its orders."""

    def __init__(self):
        self.file_manager = FileManager()
        self.menu = {}          # key: item_id, value: MenuItem object
        self.orders = {}        # key: order_id, value: Order object
        self.next_order_id = 1  # simple counter used to generate order IDs
        self.load_menu()

    def load_menu(self):
        """Load the menu from menu.csv into memory."""
        for row in self.file_manager.read_menu():
            item = MenuItem(row["item_id"], row["name"], row["price"],
                             row["category"], row["is_available"])
            self.menu[item.item_id] = item

    def save_menu(self):
        """Save the current menu back to menu.csv."""
        self.file_manager.write_menu(list(self.menu.values()))

    def add_menu_item(self, item_id, name, price, category):
        """Add a brand new item to the menu."""
        if item_id in self.menu:
            print("A menu item with this ID already exists.")
            return
        self.menu[item_id] = MenuItem(item_id, name, price, category)
        print(f"'{name}' added to the menu.")

    def remove_menu_item(self, item_id):
        """Remove an item from the menu completely."""
        if item_id in self.menu:
            removed = self.menu.pop(item_id)
            print(f"'{removed.name}' removed from the menu.")
        else:
            print("No menu item with that ID was found.")

    def list_menu(self):
        """Print every item currently on the menu."""
        if not self.menu:
            print("The menu is empty.")
            return
        for item in self.menu.values():
            item.display_info()

    def create_order(self, table_number):
        """Create a new, empty order for a given table and return its ID."""
        order_id = self.next_order_id
        self.orders[order_id] = Order(order_id, table_number)
        self.next_order_id += 1
        print(f"Created order #{order_id} for table {table_number}.")
        return order_id

    def add_item_to_order(self, order_id, item_id, quantity):
        """
        Add a menu item to an existing order.

        Raises:
            ValueError: if the order does not exist.
            ItemNotAvailableError: if the menu item does not exist or is
                currently unavailable.
        """
        if order_id not in self.orders:
            raise ValueError("Order not found.")

        if item_id not in self.menu:
            raise ItemNotAvailableError("Menu item not found.")

        item = self.menu[item_id]
        if not item.is_available:
            raise ItemNotAvailableError(f"'{item.name}' is currently unavailable.")

        order = self.orders[order_id]
        order.add_item(item.item_id, item.name, item.price, quantity)
        print(f"Added {quantity} x '{item.name}' to order #{order_id}.")

    def view_order(self, order_id):
        """Display the current contents and total of one order."""
        if order_id not in self.orders:
            raise ValueError("Order not found.")
        self.orders[order_id].display_info()

    def list_open_orders(self):
        """Print every order that is still open (not yet paid)."""
        open_orders = [o for o in self.orders.values() if o.status == "Open"]
        if not open_orders:
            print("There are no open orders.")
            return
        for order in open_orders:
            order.display_info()

    def close_order(self, order_id):
        """
        Finalize an order: mark it as paid, save its receipt to file,
        and return the final total.
        """
        if order_id not in self.orders:
            raise ValueError("Order not found.")

        order = self.orders[order_id]
        if not order.items:
            raise ValueError("Cannot close an empty order.")

        order.status = "Paid"
        self.file_manager.save_receipt(order)
        return order.calculate_total()
