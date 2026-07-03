"""
models.py

This module defines the two "data" classes used by the restaurant system:

- MenuItem: a single dish/drink that the restaurant sells.
- Order: a customer's order, which is made up of one or more MenuItems.

Keeping these classes simple and separate from the CSV/file handling
code makes the rest of the program easier to read and test.
"""


class MenuItem:
    """Represents a single item on the restaurant menu."""

    def __init__(self, item_id, name, price, category, is_available=True):
        self.item_id = item_id
        self.name = name
        self.price = float(price)
        self.category = category
        self.is_available = is_available

    def mark_available(self):
        """Mark this item as available to order again."""
        self.is_available = True

    def mark_unavailable(self):
        """Mark this item as out of stock / not orderable."""
        self.is_available = False

    def display_info(self):
        """Print a short, human-readable summary of the menu item."""
        status = "Available" if self.is_available else "Unavailable"
        print(f"[{self.item_id}] {self.name} ({self.category}) "
              f"- ${self.price:.2f} - {status}")

    def to_dict(self):
        """Convert this menu item into a dictionary (used for saving to CSV)."""
        return {
            "item_id": self.item_id,
            "name": self.name,
            "price": self.price,
            "category": self.category,
            "is_available": self.is_available,
        }


class Order:
    """
    Represents a single customer order for one table.

    Each order stores a snapshot of the items ordered (name, price and
    quantity at the time they were added), so the order still makes
    sense even if the menu changes later.
    """

    def __init__(self, order_id, table_number, status="Open"):
        self.order_id = order_id
        self.table_number = table_number
        self.status = status  # "Open" while ordering, "Paid" once closed
        self.items = []  # list of dicts: item_id, name, price, quantity

    def add_item(self, item_id, name, price, quantity):
        """
        Add a menu item to this order.
        If the item is already in the order, increase its quantity instead
        of adding a duplicate line.
        """
        for line in self.items:
            if line["item_id"] == item_id:
                line["quantity"] += quantity
                return
        self.items.append({
            "item_id": item_id,
            "name": name,
            "price": price,
            "quantity": quantity,
        })

    def remove_item(self, item_id):
        """Remove a menu item from this order by its item_id."""
        self.items = [line for line in self.items if line["item_id"] != item_id]

    def calculate_total(self):
        """Return the total price of everything currently in the order."""
        total = 0.0
        for line in self.items:
            total += line["price"] * line["quantity"]
        return total

    def display_info(self):
        """Print a formatted summary of the order, like a mini receipt."""
        print(f"\nOrder #{self.order_id} - Table {self.table_number} "
              f"- Status: {self.status}")
        if not self.items:
            print("  (no items yet)")
        for line in self.items:
            line_total = line["price"] * line["quantity"]
            print(f"  {line['quantity']} x {line['name']} "
                  f"@ ${line['price']:.2f} = ${line_total:.2f}")
        print(f"  TOTAL: ${self.calculate_total():.2f}")

    def to_receipt_text(self):
        """Build a plain-text receipt for this order (used when saving to file)."""
        lines = [f"Order #{self.order_id} - Table {self.table_number}"]
        for line in self.items:
            line_total = line["price"] * line["quantity"]
            lines.append(f"  {line['quantity']} x {line['name']} "
                          f"@ ${line['price']:.2f} = ${line_total:.2f}")
        lines.append(f"  TOTAL: ${self.calculate_total():.2f}")
        lines.append("-" * 40)
        return "\n".join(lines)
