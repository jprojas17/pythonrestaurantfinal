"""
file_manager.py

This module handles all reading and writing of files:

- menu.csv     : stores the list of menu items (structured data -> CSV)
- receipts.txt : stores a running log of closed/paid orders (plain text)

Putting all file access in one class means the rest of the program does
not need to know or care about file paths, CSV formatting, etc.
"""

import csv
import os


class FileManager:
    """Handles reading and writing the restaurant's data files."""

    def __init__(self, menu_file="data/menu.csv", receipts_file="data/receipts.txt"):
        self.menu_file = menu_file
        self.receipts_file = receipts_file

    def read_menu(self):
        """
        Read menu.csv and return a list of dictionaries, one per menu item.
        Returns an empty list if the file does not exist yet (e.g. first run).
        """
        menu_data = []
        if not os.path.exists(self.menu_file):
            return menu_data

        try:
            with open(self.menu_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # CSV stores everything as text, so convert types back
                    row["price"] = float(row["price"])
                    row["is_available"] = row["is_available"] == "True"
                    menu_data.append(row)
        except IOError as error:
            print(f"Error reading menu file: {error}")

        return menu_data

    def write_menu(self, menu_items):
        """
        Write a list of MenuItem objects to menu.csv.
        Creates the data folder first if it doesn't already exist.
        """
        os.makedirs(os.path.dirname(self.menu_file), exist_ok=True)
        try:
            with open(self.menu_file, "w", newline="", encoding="utf-8") as file:
                fieldnames = ["item_id", "name", "price", "category", "is_available"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                for item in menu_items:
                    writer.writerow(item.to_dict())
        except IOError as error:
            print(f"Error writing menu file: {error}")

    def save_receipt(self, order):
        """
        Append a finalized order's receipt to receipts.txt.
        Using "a" (append) mode means previous receipts are never overwritten.
        """
        os.makedirs(os.path.dirname(self.receipts_file), exist_ok=True)
        try:
            with open(self.receipts_file, "a", encoding="utf-8") as file:
                file.write(order.to_receipt_text() + "\n")
        except IOError as error:
            print(f"Error saving receipt: {error}")

    def read_receipts(self):
        """Return the full contents of receipts.txt as a string (sales history)."""
        if not os.path.exists(self.receipts_file):
            return "No receipts have been saved yet."

        try:
            with open(self.receipts_file, "r", encoding="utf-8") as file:
                return file.read()
        except IOError as error:
            print(f"Error reading receipts file: {error}")
            return ""
