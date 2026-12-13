inventory = {
    "GPU workstation": (4, "good"),
    "Keyboard": (10, "good"),
    "Mouse": (8, "damaged")
}


def add_item(name, quantity, condition="good"):
    inventory[name] = (quantity, condition)
    print("Item added successfully.")


def update_quantity(name, quantity):
    if name in inventory:

        # Tuples are immutable, so rebuild the tuple with the new quantity.
        condition = inventory[name][1]
        inventory[name] = (quantity, condition)

        print("Quantity updated.")

    else:
        print("Item not found.")


def delete_item(name):
    if name in inventory:
        del inventory[name]
        print("Item deleted.")
    else:
        print("Item not found.")


def search_item(name):
    if name in inventory:
        print("Item:", name)
        print("Details:", inventory[name])
    else:
        print("Item not found.")


def list_items():
    conditions = set()

    print("\nINVENTORY LIST")

    for name, details in inventory.items():
        print(name, ":", details)
        conditions.add(details[1])

    print("Conditions:", conditions)


def exit_program():
    print("Exiting Inventory Manager.")


while True:

    print("\n===== AI LAB INVENTORY =====")
    print("1. Add Item")
    print("2. Update Quantity")
    print("3. Delete Item")
    print("4. Search Item")
    print("5. List Everything")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter item name: ")
        quantity = int(input("Enter quantity: "))
        condition = input("Enter condition: ")
        add_item(name, quantity, condition)

    elif choice == "2":
        name = input("Enter item name: ")
        quantity = int(input("Enter new quantity: "))
        update_quantity(name, quantity)

    elif choice == "3":
        name = input("Enter item name: ")
        delete_item(name)

    elif choice == "4":
        name = input("Enter item name: ")
        search_item(name)

    elif choice == "5":
        list_items()

    elif choice == "6":
        list_items()
        exit_program()
        break

    else:
        print("Invalid choice! Try again.")