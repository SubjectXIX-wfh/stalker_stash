from classes import Item, Stash


def main():
    stash = Stash()

    input_1 = Item("Medkit", 5)
    input_2 = Item("Bandages", 10)
    input_3 = Item("Medkit", 3)

    stash.add_to_stash(input_1)
    stash.add_to_stash(input_2)
    stash.add_to_stash(input_3)
    stash.list_items()

main()
