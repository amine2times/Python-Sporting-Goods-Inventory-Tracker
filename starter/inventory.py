"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json


class Item:
    """
    TODO: rename this class to something that fits your scenario, and
    write a real docstring. What does one of these represent? At minimum
    you'll need a name and a quantity. Add what your stakeholder asked
    for, not more and not less.
    """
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
Running_Shoes = Item("running_shoes", 5, "M", "footwear")
Water_Bottle = Item("water bottle", 2, "32oz", "accessories")
print(f"is lowstock for running shoes {Running_Shoes.is_low_stock()}")
print(f"is lowstock for water bottle {Water_Bottle.is_low_stock()}")

def read_batch_file(filepath):
    """
    Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. Deciding whether a line is usable happens in
    validate_line(), not here. Use this docstring as the model for the
    ones you write below: what the function does, what it takes, and what
    it returns.
    """
    # TODO: implement
    lines = []

    with open(filepath, "r") as file:
        for line in file:
            lines.append(line.strip())

    return lines

def get_command(fields):
    """Identify the command and check its required fields."""
    command = fields[0].upper()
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
    """TODO: write your own docstring. What makes an ADD, REMOVE, or
    SEARCH line valid? What do you return for a valid line, and what for
    an invalid one?"""
    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.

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
    """TODO: write your own docstring."""
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.

    """Apply transactions in file order and return a dictionary of items."""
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
    """TODO: write your own docstring."""
    # TODO: implement
    return items.get(name.casefold())
    pass


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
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
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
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
