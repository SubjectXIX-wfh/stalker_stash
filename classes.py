


class Item():

    def __init__(self, name: str, quantity: int, favorited: bool = False) -> None:
        self.name = name
        self.quantity = quantity
        self.favorited = favorited

class Stash():


    def __init__(self) -> None:
        # self.name = name
        # self.total = total
        self.stash = []

    def add_to_stash(self, item: Item) -> None:
        for existing_item in self.stash:
            if item.name == existing_item.name:
                existing_item.quantity += item.quantity
                return

        self.stash.append(item)


    def remove_from_stash(self, item: Item) -> None:

        for i in range(len(self.stash)):
            if self.stash[i].name == item.name:
                self.stash.pop(i)
            else:
                continue

    def list_items(self):
        print("==================================STALKER's Stash==================================")
        for item in self.stash:
            print(f"{item.name}: {item.quantity}")
        print("==================================END OF LIST======================================")
