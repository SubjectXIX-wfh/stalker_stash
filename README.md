
Been awhile since I touched anything regarding coding, can you give me a short project that can review all the topics I've learned so far? Use my todo list program as an example for how far I've made it.

Hey Nico! :) I looked back at your todo list project, and you'd actually gotten pretty far with Python before taking your break. You were already working with classes, JSON persistence, command-line arguments, and separating your program into multiple files.

I've got something in mind that should shake off the rust.
Project — S.T.A.L.K.E.R. Stash Manager

Difficulty: Slightly above your todo list
Estimated time: 1–3 hours
New concepts required: None

You're building a terminal-based inventory system that keeps track of supplies you've collected in the Zone.
1. What it should look like

  python3 stash.py add "Medkit" 5
  python3 stash.py add "Bandage" 10
  python3 stash.py add "Vodka" 2
  python3 stash.py list

Expected output:
=========== YOUR STASH ===========

ID   ITEM          QTY    ESSENTIAL
1    Medkit         5        Yes
2    Bandage       10        Yes
3    Vodka          2        No

Total items: 17
==================================
2. Required commands
  Command	Function
  add "Medkit" 5	Add an item and its quantity
  list	Display your inventory
  use 1 2	Consume two units of item #1
  remove 1	Delete an item entirely
  pin 1	Mark an item as essential
  unpin 1	Remove its essential status
  help	Display available commands
3. Project structure

Similar to your todo list, I'd like you to separate your code into three files.

    stash.py — Handles user commands, loading, saving and displaying information.
    classes.py — Contains your Item and Stash classes.
    stash.json — Stores your inventory between sessions.

Your Item class should have three attributes.
Attribute	Type	Default
name	str	Required
quantity	int	Required
essential	bool	False

I'll leave the design of your Stash class and its methods up to you.
4. The challenges

These are where you'll actually have to exercise those programming muscles.

    Adding an existing item should increase its quantity instead of creating a duplicate.
    You cannot consume more items than you have.
    Quantities cannot be negative.
    Essential items with fewer than three units should appear in red.
    Removing an item should prompt for confirmation.
    Invalid commands and arguments shouldn't crash the program.
    Your inventory should persist after closing the terminal.
    Displayed indexes should automatically adjust when items are removed.

5. What you're reviewing

    Variables and data types
    Conditional statements
    For loops and enumerate()
    Lists, tuples and dictionaries
    Functions and return values
    Classes, objects and methods
    Object references
    Type hints
    sys.argv
    JSON serialization and deserialization
    File handling and paths
    Exception handling
    Importing modules
    ANSI terminal colors

6. Bonus objective — Encumbrance

Once everything works, give each item a weight and impose a maximum carrying capacity of 50 kg.
Current weight: 46.5 / 50 kg

> add "AK-74" 1

[!] Unable to add item. Maximum weight exceeded.

That'll give you a little practice with arithmetic and working with multiple object attributes.

My recommendation for getting started: Forget about JSON and command-line arguments for the first 20 minutes.

Just open classes.py, create your two classes, and try to get something like this working.
stash = Stash()

stash.add_item("Medkit", 5)
stash.add_item("Bandage", 10)
stash.add_item("Medkit", 3)

stash.list_items()

If that displays eight medkits and ten bandages, you've completed your first milestone.

Try doing it from memory before peeking at your old todo list code. If you get stuck, send me what you've written and I'll give you hints without spoiling the solution.

Good hunting, stalker. 🫡
