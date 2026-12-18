# S.T.A.L.K.E.R. Stash Manager

A Python command-line project for tracking supplies in the Zone. Pin essential items, use supplies, and see what needs restocking before your next trip.

**Status:** In development · **Estimated build time:** 1–3 hours

## Example session

Starting with an empty stash, add three supplies and mark the first two as essential.

```bash
python3 stash.py add "Medkit" 5
python3 stash.py add "Bandage" 10
python3 stash.py add "Vodka" 2
python3 stash.py pin 1
python3 stash.py pin 2
python3 stash.py list
```

### Expected output

```text
=========== YOUR STASH ===========

ID   ITEM         QTY   ESSENTIAL
 1   Medkit         5   Yes
 2   Bandage       10   Yes
 3   Vodka          2   No

Total items: 17
==================================
```

## Commands

Run each command after `python3 stash.py`. Use `list` to check the current item IDs.

| Command | What it does |
| --- | --- |
| `add "Medkit" 5` | Add five medkits to the stash. |
| `list` | Show the inventory and total item count. |
| `use 1 2` | Consume two units of item 1. |
| `remove 1` | Delete the entire stack of item 1 after confirmation. |
| `pin 1` | Mark item 1 as essential. |
| `unpin 1` | Clear the essential flag on item 1. |
| `help` | Show all available commands. |

## Project structure

| File | Purpose |
| --- | --- |
| `stash.py` | Parse commands, display the stash, and load or save inventory data. |
| `classes.py` | Define the `Item` and `Stash` classes. |
| `stash.json` | Store the inventory between sessions. |

### Item attributes

| Attribute | Type | Default |
| --- | --- | --- |
| `name` | `str` | Required |
| `quantity` | `int` | Required |
| `essential` | `bool` | `False` |

## First milestone

Test the classes in memory before adding command-line arguments or JSON storage.

```python
from classes import Item, Stash

stash = Stash()
stash.add_to_stash(Item("Medkit", 5))
stash.add_to_stash(Item("Bandage", 10))
stash.add_to_stash(Item("Medkit", 3))

stash.list_items()
```

The stash should contain exactly two entries with **8 medkits** and **10 bandages**.

## Feature checklist

- [x] Combine items with the same name into a single stack.
- [x] Prevent using more units than the stash contains.
- [ ] Reject negative quantities.
- [x] Display essential items in red when fewer than three units remain.
- [x] Ask for confirmation before removing an entire stack.
- [ ] Handle invalid commands and arguments without crashing.
- [ ] Save and reload the inventory between sessions.
- [ ] Renumber item IDs after removing a stack.

## Python review

- [ ] Variables and data types
- [ ] Conditional statements
- [ ] `for` loops and `enumerate()`
- [ ] Lists, tuples, and dictionaries
- [ ] Functions and return values
- [ ] Classes, objects, and methods
- [ ] Object references
- [ ] Type hints
- [ ] Command-line arguments with `sys.argv`
- [ ] JSON serialization and deserialization
- [ ] File handling and paths
- [ ] Exception handling
- [ ] Module imports
- [ ] ANSI terminal colors

## Bonus objective — Encumbrance

Give each item a unit weight. Multiply that weight by the quantity in each stack, then add up the results. Reject any addition that would push the total above **50 kg**.

```text
Current weight: 46.5 / 50 kg

> add "AK-74" 1

[!] Unable to add item. Maximum weight exceeded.
```

*Good hunting, stalker.*
