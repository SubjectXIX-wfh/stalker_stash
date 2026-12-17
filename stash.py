from classes import Item, Stash


def main():
    stash = Stash("STALKER")

    input_1 = Item("Medkit", 5)
    input_2 = Item("Bandages", 10)
    input_3 = Item("Medkit", 3)

    stash.add_to_stash(input_1)
    stash.add_to_stash(input_2)
    stash.add_to_stash(input_3)
    stash.list_items()

    stash.use_item(1, 2)
    stash.list_items()
    stash.use_item(1, 10)
    stash.list_items()

    stash.add_to_stash(Item("Vodka", 3))
    stash.list_items()

    stash.pin_item(3)
    stash.list_items()

    stash.unpin_item(3)
    stash.list_items()

    stash.remove_from_stash("Vodka")
    stash.list_items()

main()
