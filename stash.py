from classes import Item, Stash
import sys, json

def main():
    stash = Stash("STALKER")

    match sys.argv[1]:
        case 'add':
            stash.add_to_stash(Item(sys.argv[2], int(sys.argv[3])))
        case 'list':
            stash.list_items()
        case 'remove':
            stash.remove_from_stash(sys.argv[2])
        case 'use':
            stash.use_item(int(sys.argv[2]), int(sys.argv[3]))
        case 'pin':
            stash.pin_item(int(sys.argv[2]))
        case 'unpin':
            stash.unpin_item(int(sys.argv[2]))
        case 'help':
            print(f"{'List of commands':>15}")
            print(f"""{'add: add items to your stash by quantity':>15}
                {'list: list current stash by IDs, name, and quantity, showcases important items in yellow and said items running low in red':>15}
                {'remove: remove entire stack of item by given name':>15}
                {'use: use item by specified ID number and quantity':>15}
                {'pin: will pin the provided ID number as essential':>15}
                {'unpin: will unpin the provided ID number':>15}
                {'help: will print list of commands':>15}""")


main()
