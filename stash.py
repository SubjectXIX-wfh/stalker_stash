import json
from multiprocessing import Value
import sys

from classes import Item, Stash


def convert_to_json(stash: Stash) -> None:
    list_of_info = []

    if stash:
        for existing_item in stash.stash:
            converted_info = {}
            converted_info['name'] = existing_item.name
            converted_info['quantity'] = existing_item.quantity
            converted_info['essential'] = existing_item.favorited
            list_of_info.append(converted_info)

    with open("stash.json", "w") as file:
        json.dump(list_of_info, file, indent=4)

def convert_to_stash() -> Stash:
    stash = Stash("STALKER")
    try:
        with open("stash.json", "r") as file:
            info = json.load(file)
    except FileNotFoundError:
        return stash

    for item in info:
        stash_item = Item(item["name"], item["quantity"], item["essential"])
        stash.add_to_stash(stash_item)

    return stash


def main():
    stash = convert_to_stash()
    try:
        try:
            if int(sys.argv[3]) < 0 or int(sys.argv[2]) < 0:
                raise ValueError("Error! No negative values!")
        except ValueError:
            if int(sys.argv[3]) < 0:
                raise ValueError("Error! No negative values!")
    except IndexError:
        pass

    try:
        match sys.argv[1]:
            case 'add':
                stash.add_to_stash(Item(sys.argv[2], int(sys.argv[3])))
                print(f"Adding {sys.argv[3]} {sys.argv[2]}s...")
            case 'list':
                stash.list_items()
            case 'remove':
                stash = stash.remove_from_stash(sys.argv[2])
            case 'use':
                stash.use_item(int(sys.argv[2]), int(sys.argv[3]))
            case 'pin':
                stash.pin_item(int(sys.argv[2]))
            case 'unpin':
                stash.unpin_item(int(sys.argv[2]))
            case 'help':
                print(f"{'List of commands':^15}")
                print(f"""{'add: add items to your stash by quantity':>15}
                    {'list: list current stash by IDs, name, and quantity, showcases important items in yellow and said items running low in red':>40}
                    {'remove: remove entire stack of item by given name':>15}
                    {'use: use item by specified ID number and quantity':>15}
                    {'pin: will pin the provided ID number as essential':>15}
                    {'unpin: will unpin the provided ID number':>15}
                    {'help: will print list of commands':>15}""")
            case _:
                print("Not a command! Please use 'help' for a list of commands!")
    except IndexError:
        print("Error! Please refer to the help command for a list of commands!")

    convert_to_json(stash)



main()
