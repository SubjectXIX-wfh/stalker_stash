import constants as colors


class Item():

    def __init__(self, name: str, quantity: int, favorited: bool = False) -> None:
        self.name = name
        self.quantity = quantity
        self.favorited = favorited

class Stash():


    def __init__(self, name: str, total: int = 0) -> None:
        self.name = name
        self.total = total
        self.stash = []

    def add_to_stash(self, item: Item) -> None:
        for existing_item in self.stash:
            if item.name == existing_item.name:
                existing_item.quantity += item.quantity
                return

        self.stash.append(item)


    def remove_from_stash(self, name: str) -> None:

        for i in range(len(self.stash)):
            if self.stash[i].name == name:
                confirm: str = input(f"{colors.RED}Are you sure you want to remove the stack? y/n{colors.RESET}\n")
                if confirm == 'y':
                    self.stash.pop(i)
                else:
                    return
            else:
                continue

    def use_item(self, index: int, amount: int) -> None:
        for id, existing_item in enumerate(self.stash):
            if id == index-1:
                if amount > existing_item.quantity:
                    print(f"Error! Not enough {existing_item.name}s available!")
                    return
                else:
                    print(f"Used {amount} {existing_item.name}s!")
                    existing_item.quantity -= amount
                    print(f"There's {existing_item.quantity} left!")

    def pin_item(self, index: int) -> None:
        for id, existing_item in enumerate(self.stash):
            if id == index-1:
                existing_item.favorited = True
                print("Pinned!")

    def unpin_item(self, index: int) -> None:
        for id, existing_item in enumerate(self.stash):
            if id == index-1:
                 existing_item.favorited = False
                 print("Unpinned!")


    def list_items(self):
        print(f"=================================={self.name}'s Stash==================================")
        print(f"{'ID':^15}{'ITEM':^15}{'QUANTITY':^15}")
        for index, item in enumerate(self.stash):
            self.total += item.quantity
            if item.quantity <= 3 and item.favorited == True:
                print(f"{colors.RED}{index+1:^15}{item.name:^15}{item.quantity:^15}{colors.RESET}")
            elif item.favorited == True:
                print(f"{colors.YELLOW}{index+1:^15}{item.name:^15}{item.quantity:^15}{colors.RESET}")
            else:
                print(f"{index+1:^15}{item.name:^15}{item.quantity:^15}")

        print(f"Total: {self.total}")
        print("==================================END OF LIST======================================")
        self.total = 0
