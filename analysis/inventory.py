import json


class Item:
    """
    This class represent an individual item available from the dataset provided. It will include name, quantity of the item as well as category it belongs to.
    """
    def __init__(self, name, quantity, size, category):
        # TODO: add your own parameters (self, plus each attribute you're
        # tracking) and store each one as self.whatever = whatever.

        self.name = name
        self.quantity = quantity
        self.size = size
        self.category = category
        pass


    def is_low_stock(self):
        """This will return True or False whether the item has inventory less than 3 available  """
        if self.quantity < 3:
            return True
        else:
            return False
        # TODO: return True or False. Your stakeholder didn't say what
        # "low" means, so decide, and write down the assumption in
        # REFLECTION.md's "Assumptions" section.
        pass
    

def read_batch_file(filepath):
    lines = []

    with open(filepath, "r") as file:
        for line in file:
            lines.append(line.strip())

    return lines

def get_command(fields):
    """Identify the command and check its required fields."""
    command = fields[0].casefold()
    expected_counts = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}

    if command not in expected_counts:
        return None, f"unknown command {fields[0]!r}"

    expected_count = expected_counts[command]
    if len(fields) != expected_count:
        return None, f"{command} requires {expected_count} fields, got {len(fields)}"

    if command == "ADD" and not fields[3]:
        return None, "missing category"

    return command, None


def validate_line(line):
    """Return (fields, None) for a valid line or (None, reason) for an invalid line."""
    fields = [field.strip() for field in line.split(",")]

    if fields == [""]:
        return None, "blank line"

    command, reason = get_command(fields)
    if reason is not None:
        return None, reason

    if not fields[1]:
        return None, "missing item name"

    if command in ("ADD", "REMOVE"):
        if not fields[2]:
            return None, "missing quantity"

        try:
            quantity = int(fields[2])
        except ValueError:
            return None, "quantity must be a whole number"

        if quantity <= 0:
            return None, "quantity must be greater than zero"

        fields[2] = quantity

    fields[0] = command
    return fields, None

    pass


def process_transactions(lines):
    """Apply transactions in order, print search results and skip reasons, and return the inventory dictionary."""
    items_by_name = {}

    for line_number, line in enumerate(lines, start=1):
        fields, reason = validate_line(line)

        if reason is not None:
            print(f"Line {line_number} skipped — {reason}")
            continue

        command, name = fields[:2]
        item = find_item(items_by_name, name)

        if command == "ADD":
            _, _, quantity, category = fields

            if item is None:
                items_by_name[name.casefold()] = Item(
                    name=name,
                    quantity=quantity,
                    size=None,
                    category=category,
                )
            else:
                item.quantity += quantity

        elif command == "REMOVE":
            quantity = fields[2]

            if item is None:
                print(f"Line {line_number} skipped — {name} was never added")
            elif quantity > item.quantity:
                print(
                    f"Line {line_number} skipped — tried to remove {quantity} "
                    f"of {name}, but only {item.quantity} are in stock"
                )
            else:
                item.quantity -= quantity

        elif command == "SEARCH":
            if item is None:
                print(f"{name} was not found")
            else:
                print(f"{item.name} has {item.quantity} in stock")

    return items_by_name
    pass


def find_item(items, name):
    """Return the item by name, ignoring capitalization, or None if missing."""
    return items.get(name.casefold())
    pass


def export_to_json(items, filepath="inventory.json"):
    """Write the inventory to a JSON file and return the file path."""
    records = []

    for item in items.values():
        records.append({
            "name": item.name,
            "quantity": item.quantity,
            "size": item.size,
            "category": item.category,
        })

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

    return filepath
    pass


def print_summary(items):
    """Print all inventory items and a separate list of low-stock items."""
    low_stock_items = []

    print("\nInventory summary")
    for item in items.values():
        print(f"{item.name} | {item.category} | Quantity: {item.quantity}")

        if item.is_low_stock():
            low_stock_items.append(item)

    print("\nLow-stock items")
    if low_stock_items:
        for item in low_stock_items:
            print(f"{item.name} | Quantity: {item.quantity}")
    else:
        print("No items are low in stock.")
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("data/athletic_transactions.txt")

items = process_transactions(lines)
print_summary(items)
export_to_json(items)
