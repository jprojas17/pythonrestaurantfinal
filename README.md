# Restaurant Order & Billing System

A simple Python application for managing a restaurant's
menu, taking table orders, and generating bills.

## Purpose

Small restaurants often just need a way to keep track of
their menu and what each table has ordered, without a full point-of-sale
system. This program lets a staff member:

- Manage the menu (add, remove, and view items)
- Open a new order for a table
- Add items to that order
- View an order's current items and running total
- Close an order, print the final bill, and save it as a receipt

## Project Structure

```
restaurant_system/
 main.py            # Program entry point / interactive menu
 models.py          # MenuItem and Order classes
 restaurant.py      # Restaurant class (core business logic)
 file_manager.py    # FileManager class (all file reading/writing)
 data/
 menu.csv           # Sample starter menu (loaded automatically)
 receipts.txt       # Created automatically once an order is closed
 

## Running the Program

From inside the `restaurant_system` folder, run:

```
python3 main.py
```

You will see a numbered menu. Type the number of the option you want
and press Enter.

## Example Usage

```
===== RESTAURANT ORDER & BILLING SYSTEM =====
1. Add a menu item
2. Remove a menu item
3. View menu
4. Create a new order (for a table)
5. Add an item to an order
6. View an order
7. Close an order and print the bill
8. View all open orders
9. Save menu and exit
Enter your choice (1-9): 4
Enter table number: 5
Created order #1 for table 5.

Enter your choice (1-9): 5
Enter order ID: 1
Enter item ID: M01
Enter quantity: 2
Added 2 x 'Margherita Pizza' to order #1.

Enter your choice (1-9): 6
Enter order ID: 1

Order #1 - Table 5 - Status: Open
  2 x Margherita Pizza @ $8.50 = $17.00
  TOTAL: $17.00

Enter your choice (1-9): 7
Enter order ID: 1
Order #1 closed. Amount due: $17.00
```

If you enter an item ID that doesn't exist on the menu, or that has been
marked unavailable, the program catches the error and lets you try
again instead of crashing:

```
Enter your choice (1-9): 5
Enter order ID: 1
Enter item ID: M99
Enter quantity: 1
Could not add item: Menu item not found.
```

## Key Features

- **Menu management** — add, remove, and list menu items, each with an
  ID, name, price, category, and availability status.
- **Order management** — create an order per table, add multiple items
  (with automatic quantity merging if the same item is added twice),
  view a running total, and close the order.
- **Persistent data** — the menu is saved to and loaded from
  `data/menu.csv`; every closed order is appended to `data/receipts.txt`
  so no sales history is lost between runs.
- **Error handling** — invalid prices, unknown order/item IDs, and
  unavailable menu items are all caught with clear error messages
  instead of crashing the program.
- **Modular design** — the program is split into four files
  (`main.py`, `models.py`, `restaurant.py`, `file_manager.py`), each
  with a single, clear responsibility.

## Key Files

| File              | Responsibility                                         |
|-------------------|---------------------------------------------------------|
| `main.py`         | Displays the menu and handles user input                |
| `models.py`       | `MenuItem` and `Order` classes                           |
| `restaurant.py`   | `Restaurant` class — the core business logic             |
| `file_manager.py` | `FileManager` class — reads/writes CSV and text files    |
| `data/menu.csv`   | Sample menu data loaded on startup                       |
| `data/receipts.txt` | Log of every closed order (created automatically)      |

## Author

Juan Pablo Rojas 


