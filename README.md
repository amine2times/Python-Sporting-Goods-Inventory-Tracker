# Sporting Goods Inventory Tracker

A Python command-line tool that helps a sporting goods store track stock, look up products, and spot items that need restocking.

## Business scenario

Jordan manages a local sporting goods store and needs to check availability quickly while helping customers. The tracker lets staff look up items, see how many are in stock, and identify what needs restocking.

## What it does

The tracker reads 430 transaction lines in order. `ADD` creates or restocks an item, `REMOVE` reduces available stock, and `SEARCH` reports the current quantity. The script prints why it skipped invalid transactions, shows the final inventory and a separate low-stock list, and writes `inventory.json`.

## Findings

A test run of all **430 transaction lines** exported **26 inventory items** and skipped **23 lines**.

- **9** failed validation because of blank lines, missing fields, invalid quantities, an extra-field line, or a misspelled command.
- **2** tried to remove items that had never been added.
- **12** tried to remove more units than were in stock.

The low-stock list flagged **Athletic Shorts (0 units)** and **Ankle Braces (1 unit)**.

These results came from a temporary copy with corrected command matching. The saved script currently skips all 430 lines and exports an empty inventory.

## Key decisions

- Each `Item` uses its name for lookup, quantity for stock tracking, and category for reporting.
- Fewer than three units counts as low stock. A removal that exceeds available stock is skipped, leaving the count unchanged.
- The inventory dictionary uses case-insensitive item names as keys, so `find_item()` takes **O(1) time on average**.
- The command parser uses `.casefold()`, so command keys and comparisons need to use lowercase values.

## How to run it

With Python 3, run this command from the repository root:

```bash
python3 analysis/inventory.py
```

The script prints its summary to the terminal and writes `inventory.json` in the repository root.

To use the search page locally, run `python3 -m http.server 8000` from the repository root after generating the export. Then [open the search page](tools/search.html).

## Reflection

- Working with the batch showed me how empty fields and quantities written as words need different checks.
- I would add a regression test for both `add` and `ADD` to catch changes that break command lookup.

[Full project reflection](analysis/REFLECTION.md)
