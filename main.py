"""
main.py

Entry point for the Restaurant Order & Billing System.
Displays a simple text menu and lets the user interact with the
Restaurant class (see restaurant.py) using plain keyboard input.
"""

from restaurant import Restaurant, ItemNotAvailableError


def print_menu():
    """Display the main menu options to the user."""
    print("\n===== RESTAURANT ORDER & BILLING SYSTEM =====")
    print("1. Add a menu item")
    print("2. Remove a menu item")
    print("3. View menu")
    print("4. Create a new order (for a table)")
    print("5. Add an item to an order")
    print("6. View an order")
    print("7. Close an order and print the bill")
    print("8. View all open orders")
    print("9. Save menu and exit")


def get_positive_int(prompt):
    """
    Ask the user for a whole number greater than zero, keep asking until
    they give a valid one. Demonstrates a loop combined with exception
    handling for bad input.
    """
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
            if value <= 0:
                print("Please enter a number greater than zero.")
                continue
            return value
        except ValueError:
            print("That's not a valid whole number, please try again.")


def main():
    """Run the main program loop."""
    restaurant = Restaurant()

    while True:
        print_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            item_id = input("Enter item ID: ").strip()
            name = input("Enter item name: ").strip()
            category = input("Enter category (e.g. Starter/Main/Drink): ").strip()
            try:
                price = float(input("Enter price: ").strip())
                restaurant.add_menu_item(item_id, name, price, category)
            except ValueError:
                print("Price must be a number, e.g. 9.99. Item was not added.")

        elif choice == "2":
            item_id = input("Enter item ID to remove: ").strip()
            restaurant.remove_menu_item(item_id)

        elif choice == "3":
            restaurant.list_menu()

        elif choice == "4":
            table_number = get_positive_int("Enter table number: ")
            restaurant.create_order(table_number)

        elif choice == "5":
            order_id = get_positive_int("Enter order ID: ")
            item_id = input("Enter item ID: ").strip()
            quantity = get_positive_int("Enter quantity: ")
            try:
                restaurant.add_item_to_order(order_id, item_id, quantity)
            except (ValueError, ItemNotAvailableError) as error:
                print(f"Could not add item: {error}")

        elif choice == "6":
            order_id = get_positive_int("Enter order ID: ")
            try:
                restaurant.view_order(order_id)
            except ValueError as error:
                print(f"Could not view order: {error}")

        elif choice == "7":
            order_id = get_positive_int("Enter order ID: ")
            try:
                total = restaurant.close_order(order_id)
                print(f"Order #{order_id} closed. Amount due: ${total:.2f}")
            except ValueError as error:
                print(f"Could not close order: {error}")

        elif choice == "8":
            restaurant.list_open_orders()

        elif choice == "9":
            restaurant.save_menu()
            print("Menu saved. Goodbye!")
            break

        else:
            print("Invalid choice, please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
