# Text Adventure Game

## 1. The problem

A text adventure game lets a player explore a world by typing commands:
moving between rooms, picking up items, and trying to achieve a goal. This
program models a small world as a dictionary of rooms, each with a
description, exits, and items. The player wins by bringing a specific item
to a specific room.

## 2. What the program does

This program:

- Defines `WORLD`: a dict mapping room names to `{description, exits, items}`.
- Defines `describe_room(room_name)`: returns a formatted string with the
  room description, items, and exits.
- `main()` runs a command loop: `go <direction>`, `take <item>`,
  `drop <item>`, `inventory`, `look`, `quit`.
- Tracks the current room and player inventory.
- Win condition: reach the library while carrying the key.
- Validates unknown commands, missing items, and blocked exits with friendly
  messages.
- Handles EOF (Ctrl+D) gracefully.

## 3. The approach, step by step

1. `WORLD` — each room: `description` (str), `exits` (dict direction->room),
   `items` (list of str).
2. `describe_room(room_name)` — joins description, items line, and exits line.
3. `main()`:
   - Print header and command list.
   - Set `current_room = "hall"`, `inventory = []`.
   - Print the starting room description.
   - Loop: read a line with `input("> ")`; split into verb and arg on the
     first space.
   - Commands:
     - `quit`: print goodbye and return.
     - `look`: re-print the room description.
     - `inventory`: print carried items or "empty".
     - `go <direction>`: look up the direction in current room's exits; if
       valid, move and print the new room; check the win condition.
     - `take <item>`: if the item is in the room, remove it from the room and
       add to inventory; otherwise say there's no such item.
     - `drop <item>`: if the item is in inventory, remove it and add to the
       room; otherwise say you're not carrying it.
     - anything else: print "Unknown command: <verb>".
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Text adventure game.

A small text-based adventure game. The player moves between rooms, picks up
and drops items, and wins by bringing a specific item to a specific room.
Uses only the standard library and a dict-based world model.
"""

import textwrap

# World model: each room has a description, exits (direction -> room), and items.
WORLD = {
    "hall": {
        "description": "You are in a grand hall with doors to the north and east.",
        "exits": {"north": "kitchen", "east": "library"},
        "items": ["key"],
    },
    "kitchen": {
        "description": "You are in a dusty kitchen. There is a door to the south.",
        "exits": {"south": "hall"},
        "items": ["cake"],
    },
    "library": {
        "description": "You are in a quiet library full of old books. A door leads west.",
        "exits": {"west": "hall"},
        "items": ["book"],
    },
}

WIN_ROOM = "library"
WIN_ITEM = "key"


def describe_room(room_name):
    """Return a description string for the given room, including items and exits."""
    room = WORLD[room_name]
    lines = [room["description"]]
    if room["items"]:
        lines.append("Items here: " + ", ".join(room["items"]))
    lines.append("Exits: " + ", ".join(sorted(room["exits"])))
    return "\n".join(lines)


def main():
    """Run the text adventure game."""
    print("Text Adventure Game")
    print("Commands: go <direction>, take <item>, drop <item>, inventory, look, quit")
    print()

    current_room = "hall"
    inventory = []

    print(describe_room(current_room))

    while True:
        try:
            command = input("> ").strip()
        except EOFError:
            print("\nGoodbye!")
            return

        if not command:
            continue

        parts = command.lower().split(None, 1)
        verb = parts[0]
        arg = parts[1] if len(parts) > 1 else ""

        if verb == "quit":
            print("Goodbye!")
            return
        elif verb == "look":
            print(describe_room(current_room))
        elif verb == "inventory":
            if inventory:
                print("Inventory: " + ", ".join(inventory))
            else:
                print("Inventory: empty")
        elif verb == "go":
            if not arg:
                print("Go where?")
                continue
            exits = WORLD[current_room]["exits"]
            if arg in exits:
                current_room = exits[arg]
                print(f"You go {arg}.")
                print(describe_room(current_room))
                # Win condition
                if (
                    current_room == WIN_ROOM
                    and WIN_ITEM in inventory
                ):
                    print("\n*** You win! You brought the key to the library. ***")
                    return
            else:
                print("You can't go that way.")
        elif verb == "take":
            if not arg:
                print("Take what?")
                continue
            if arg in WORLD[current_room]["items"]:
                WORLD[current_room]["items"].remove(arg)
                inventory.append(arg)
                print(f"You take the {arg}.")
            else:
                print(f"There is no {arg} here.")
        elif verb == "drop":
            if not arg:
                print("Drop what?")
                continue
            if arg in inventory:
                inventory.remove(arg)
                WORLD[current_room]["items"].append(arg)
                print(f"You drop the {arg}.")
            else:
                print(f"You are not carrying {arg}.")
        else:
            print(f"Unknown command: {verb}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import textwrap` — imported for potential text formatting (unused in the
  current version but available for extensions).
- `WORLD` — dict of rooms; each has `description`, `exits`, `items`.
- `WIN_ROOM` / `WIN_ITEM` — the win condition: carry `WIN_ITEM` to `WIN_ROOM`.
- `describe_room(room_name)` — builds a string: description, then "Items
  here:" if any, then "Exits:" with sorted directions.
- `main()` — prints header; sets current room and inventory; prints the
  starting room; enters the command loop.
- The loop reads `input("> ")`, splits into `verb` and `arg`, and dispatches:
  - `go`: validate direction against `WORLD[current_room]["exits"]`, move, print
    new room, check win condition (`current_room == WIN_ROOM` and
    `WIN_ITEM in inventory`).
  - `take`/`drop`: move items between room and inventory with validation.
  - `inventory`/`look`: display state.
  - `quit`: exit.
- `try/except EOFError` — handles Ctrl+D gracefully.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/91-text-adventure-game/main.py
```

Sample run (user input shown in **bold**):

```
Text Adventure Game
Commands: go <direction>, take <item>, drop <item>, inventory, look, quit

You are in a grand hall with doors to the north and east.
Items here: key
Exits: east, north
> take key
You take the key.
> go east
You go east.
You are in a quiet library full of old books. A door leads west.
Items here: book
Exits: west

*** You win! You brought the key to the library. ***
```

Real output captured from the terminal:

- `take key` → `You take the key.` (item moves from room to inventory)
- `go east` → moves to library; win condition met → victory message
- `go west` from kitchen → `You can't go that way.` (no west exit)
- `take book` when not in room → `There is no book here.`
- `quit` → `Goodbye!`

## 7. Key concepts learned

- Dict-based world modeling: rooms as data, not hardcoded logic.
- Command parsing: `split(None, 1)` separates verb from argument.
- State management: `current_room` and `inventory` persist across loop
  iterations.
- Win condition: a simple `if` checked after each move.
- `try/except EOFError`: graceful handling of input ending.

## 8. Complexity

- Time: O(1) per command (dict lookups, list operations on small collections).
- Space: O(1) for the fixed world plus O(inventory size).

## 9. Try it Yourself

Add more rooms and items to expand the world. Also add a `drop` requirement
for the win condition (e.g., must drop the key in the library, not just carry
it). Test both.