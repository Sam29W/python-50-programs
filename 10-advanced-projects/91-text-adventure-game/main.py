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