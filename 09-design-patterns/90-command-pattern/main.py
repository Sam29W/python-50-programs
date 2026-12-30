"""
Command Pattern - Encapsulate Requests as Objects

The Command pattern encapsulates a request as an object, thereby allowing
parameterization of clients with different requests, queueing of requests,
and logging of operations.
"""

from abc import ABC, abstractmethod
from typing: List, Dict, Any, Callable, Optional
from dataclasses import dataclass, field
from enum import Enum
import time
import threading
import json


# Command Interface
class Command(ABC):
    @abstractmethod
    def execute(self) -> Any:
        pass

    @abstractmethod
    def undo(self) -> Any:
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass


# Concrete Commands
class Light:
    def __init__(self, name: str):
        self.name = name
        self.on = False

    def turn_on(self):
        self.on = True
        print(f"{self.name} light ON")

    def turn_off(self):
        self.on = False
        print(f"{self.name} light OFF")


class LightOnCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.turn_on()

    def undo(self):
        self.light.turn_off()

    def get_name(self):
        return f"LightOn({self.light.name})"


class LightOffCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.turn_off()

    def undo(self):
        self.light.turn_on()

    def get_name(self):
        return f"LightOff({self.light.name})"


class Fan:
    def __init__(self, name: str):
        self.name = name
        self.speed = 0

    def set_speed(self, speed: int):
        self.speed = speed
        print(f"{self.name} fan speed: {speed}")


class FanSpeedCommand(Command):
    def __init__(self, fan: Fan, speed: int):
        self.fan = fan
        self.speed = speed
        self.prev_speed = 0

    def execute(self):
        self.prev_speed = self.fan.speed
        self.fan.set_speed(self.speed)

    def undo(self):
        self.fan.set_speed(self.prev_speed)

    def get_name(self):
        return f"FanSpeed({self.fan.name}={self.speed})"


# Macro Command (Composite)
class MacroCommand(Command):
    def __init__(self, commands: List[Command]):
        self.commands = commands

    def execute(self):
        for cmd in self.commands:
            cmd.execute()

    def undo(self):
        for cmd in reversed(self.commands):
            cmd.undo()

    def get_name(self):
        return f"Macro({len(self.commands)} commands)"


# Invoker
class RemoteControl:
    def __init__(self):
        self._commands: Dict[str, Command] = {}
        self._history: List[Command] = []

    def set_command(self, slot: str, command: Command):
        self._commands[slot] = command

    def press_button(self, slot: str):
        if slot in self._commands:
            cmd = self._commands[slot]
            cmd.execute()
            self._history.append(cmd)
            print(f"Executed: {cmd.get_name()}")
        else:
            print(f"No command assigned to {slot}")

    def press_undo(self):
        if self._history:
            cmd = self._history.pop()
            cmd.undo()
            print(f"Undid: {cmd.get_name()}")
        else:
            print("Nothing to undo")


# Command Queue for Batch Processing
class CommandQueue:
    def __init__(self):
        self._queue: List[Command] = []
        self._lock = threading.Lock()

    def enqueue(self, command: Command):
        with self._lock:
            self._queue.append(command)

    def dequeue(self) -> Optional[Command]:
        with self._lock:
            if self._queue:
                return self._queue.pop(0)
        return None

    def process_all(self):
        while True:
            cmd = self.dequeue()
            if not cmd:
                break
            cmd.execute()


# Command with Logging
class LoggedCommand(Command):
    def __init__(self, command: Command, logger: Callable = print):
        self._command = command
        self._logger = logger

    def execute(self):
        self._logger(f"[LOG] Executing: {self._command.get_name()}")
        result = self._command.execute()
        self._logger(f"[LOG] Completed: {self._command.get_name()}")
        return result

    def undo(self):
        self._logger(f"[LOG] Undoing: {self._command.get_name()}")
        self._command.undo()

    def get_name(self):
        return f"Logged({self._command.get_name()})"


# Command with Timing
class TimedCommand(Command):
    def __init__(self, command: Command):
        self._command = command

    def execute(self):
        start = time.time()
        result = self._command.execute()
        elapsed = time.time() - start
        print(f"[TIMING] {self._command.get_name()} took {elapsed:.4f}s")
        return result

    def undo(self):
        self._command.undo()

    def get_name(self):
        return f"Timed({self._command.get_name()})"


# Command for Transactional Operations
class TransactionalCommand(Command):
    def __init__(self, commands: List[Command]):
        self.commands = commands
        self.executed = []

    def execute(self):
        self.executed = []
        for cmd in self.commands:
            try:
                cmd.execute()
                self.executed.append(cmd)
            except Exception as e:
                print(f"Transaction failed: {e}")
                self.rollback()
                raise

    def rollback(self):
        for cmd in reversed(self.executed):
            try:
                cmd.undo()
            except Exception as e:
                print(f"Rollback error: {e}")

    def undo(self):
        self.rollback()

    def get_name(self):
        return f"Transaction({len(self.commands)} commands)"


# Practical Example: Text Editor Commands
class TextDocument:
    def __init__(self):
        self.text = ""
        self.cursor = 0

    def insert(self, text: str):
        self.text = self.text[:self.cursor] + text + self.text[self.cursor:]
        self.cursor += len(text)

    def delete(self, count: int):
        if self.cursor + count <= len(self.text):
            deleted = self.text[self.cursor:self.cursor + count]
            self.text = self.text[:self.cursor] + self.text[self.cursor + count:]
            return deleted
        return ""

    def move_cursor(self, position: int):
        self.cursor = max(0, min(position, len(self.text)))

    def __str__(self):
        return f"Document('{self.text}' | cursor={self.cursor})"


class InsertCommand(Command):
    def __init__(self, doc: TextDocument, text: str):
        self.doc = doc
        self.text = text
        self.prev_cursor = 0

    def execute(self):
        self.prev_cursor = self.doc.cursor
        self.doc.insert(self.text)

    def undo(self):
        self.doc.move_cursor(self.prev_cursor + len(self.text))
        self.doc.delete(len(self.text))
        self.doc.move_cursor(self.prev_cursor)

    def get_name(self):
        return f"Insert('{self.text}')"


class DeleteCommand(Command):
    def __init__(self, doc: TextDocument, count: int):
        self.doc = doc
        self.count = count
        self.deleted_text = ""

    def execute(self):
        self.deleted_text = self.doc.delete(self.count)

    def undo(self):
        self.doc.insert(self.deleted_text)

    def get_name(self):
        return f"Delete({self.count})"


class MoveCursorCommand(Command):
    def __init__(self, doc: TextDocument, position: int):
        self.doc = doc
        self.position = position
        self.prev_position = 0

    def execute(self):
        self.prev_position = self.doc.cursor
        self.doc.move_cursor(self.position)

    def undo(self):
        self.doc.move_cursor(self.prev_position)

    def get_name(self):
        return f"MoveCursor({self.position})"


# Command Persistence
class CommandSerializer:
    @staticmethod
    def to_json(command: Command) -> str:
        return json.dumps({
            "type": command.__class__.__name__,
            "name": command.get_name()
        })

    @staticmethod
    def from_json(json_str: str) -> Command:
        # In real implementation, would reconstruct command
        data = json.loads(json_str)
        return f"Deserialized: {data['name']}"


# Command Pattern with Functional Approach
class FunctionalCommand:
    def __init__(self, execute_fn: Callable, undo_fn: Callable, name: str):
        self.execute_fn = execute_fn
        self.undo_fn = undo_fn
        self.name = name

    def execute(self):
        return self.execute_fn()

    def undo(self):
        return self.undo_fn()

    def get_name(self):
        return self.name


def demo_basic_commands():
    print("--- Basic Commands ---")

    # Create devices
    living_room_light = Light("Living Room")
    bedroom_light = Light("Bedroom")
    ceiling_fan = Fan("Ceiling")

    # Create commands
    living_on = LightOnCommand(living_room_light)
    living_off = LightOffCommand(living_room_light)
    fan_high = FanSpeedCommand(ceiling_fan, 3)
    fan_off = FanSpeedCommand(ceiling_fan, 0)

    # Remote control
    remote = RemoteControl()
    remote.set_command("1", living_on)
    remote.set_command("2", living_off)
    remote.set_command("3", fan_high)
    remote.set_command("4", fan_off)

    # Test
    remote.press_button("1")  # Living room on
    remote.press_button("3")  # Fan high
    remote.press_undo()       # Fan off
    remote.press_undo()       # Living room off


def demo_macro_command():
    print("\n--- Macro Command ---")

    living = Light("Living Room")
    kitchen = Light("Kitchen")
    bedroom = Light("Bedroom")

    # Party mode macro
    party_on = MacroCommand([
        LightOnCommand(living),
        LightOnCommand(kitchen),
        LightOnCommand(bedroom)
    ])

    party_off = MacroCommand([
        LightOffCommand(living),
        LightOffCommand(kitchen),
        LightOffCommand(bedroom)
    ])

    remote = RemoteControl()
    remote.set_command("party_on", party_on)
    remote.set_command("party_off", party_off)

    remote.press_button("party_on")
    time.sleep(0.1)
    remote.press_button("party_off")


def demo_command_queue():
    print("\n--- Command Queue ---")

    queue = CommandQueue()
    doc = TextDocument()

    # Enqueue commands
    queue.enqueue(InsertCommand(doc, "Hello "))
    queue.enqueue(InsertCommand(doc, "World"))
    queue.enqueue(MoveCursorCommand(doc, 5))
    queue.enqueue(InsertCommand(doc, "!"))

    print("Processing queue...")
    queue.process_all()
    print(f"Document: {doc}")


def demo_logged_timed():
    print("\n--- Logged & Timed Commands ---")

    doc = TextDocument()
    cmd = InsertCommand(doc, "Hello World")

    # Wrap with logging and timing
    logged = LoggedCommand(cmd)
    timed = TimedCommand(logged)

    timed.execute()
    print(f"Document: {doc}")

    timed.undo()
    print(f"After undo: {doc}")


def demo_transactional():
    print("\n--- Transactional Commands ---")

    doc = TextDocument()

    # Transaction: insert multiple things
    txn = TransactionalCommand([
        InsertCommand(doc, "Chapter 1\n"),
        InsertCommand(doc, "Chapter 2\n"),
        InsertCommand(doc, "Chapter 3\n"),
    ])

    txn.execute()
    print(f"After transaction: {doc}")

    txn.undo()
    print(f"After rollback: {doc}")


def demo_text_editor():
    print("\n--- Text Editor Commands ---")

    doc = TextDocument()
    history = []

    # Simulate typing
    commands = [
        InsertCommand(doc, "Hello"),
        InsertCommand(doc, " "),
        InsertCommand(doc, "World"),
        MoveCursorCommand(doc, 5),
        InsertCommand(doc, ","),
        MoveCursorCommand(doc, 12),
        InsertCommand(doc, "!"),
    ]

    for cmd in commands:
        cmd.execute()
        history.append(cmd)
        print(f"  {cmd.get_name()} -> {doc}")

    # Undo last 3
    print("\nUndoing last 3 commands:")
    for _ in range(3):
        cmd = history.pop()
        cmd.undo()
        print(f"  Undid {cmd.get_name()} -> {doc}")


def demo_functional_commands():
    print("\n--- Functional Commands ---")

    value = 0

    def increment():
        nonlocal value
        value += 1
        print(f"Value: {value}")

    def decrement():
        nonlocal value
        value -= 1
        print(f"Value: {value}")

    cmd = FunctionalCommand(increment, decrement, "Counter")

    cmd.execute()
    cmd.execute()
    cmd.undo()


def demo_undo_redo():
    print("\n--- Undo/Redo Manager ---")

    class UndoRedoManager:
        def __init__(self):
            self.undo_stack = []
            self.redo_stack = []

        def execute(self, command: Command):
            command.execute()
            self.undo_stack.append(command)
            self.redo_stack.clear()

        def undo(self):
            if self.undo_stack:
                cmd = self.undo_stack.pop()
                cmd.undo()
                self.redo_stack.append(cmd)

        def redo(self):
            if self.redo_stack:
                cmd = self.redo_stack.pop()
                cmd.execute()
                self.undo_stack.append(cmd)

    doc = TextDocument()
    manager = UndoRedoManager()

    manager.execute(InsertCommand(doc, "Hello"))
    manager.execute(InsertCommand(doc, " World"))
    manager.execute(InsertCommand(doc, "!"))
    print(f"Document: {doc}")

    manager.undo()
    print(f"After undo: {doc}")

    manager.undo()
    print(f"After undo: {doc}")

    manager.redo()
    print(f"After redo: {doc}")


def main():
    print("=" * 60)
    print("COMMAND PATTERN")
    print("=" * 60)

    demo_basic_commands()
    demo_macro_command()
    demo_command_queue()
    demo_logged_timed()
    demo_transactional()
    demo_text_editor()
    demo_functional_commands()
    demo_undo_redo()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try command (or press Enter to skip):")
    try:
        doc = TextDocument()
        remote = RemoteControl()

        while True:
            print("\nCommands:")
            print("  insert text - insert text")
            print("  delete n - delete n chars")
            print("  move pos - move cursor")
            print("  undo - undo last")
            print("  redo - redo last")
            print("  show - show document")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'insert':
                text = ' '.join(cmd[1:])
                remote.set_command("insert", InsertCommand(doc, text))
                remote.press_button("insert")
            elif cmd[0] == 'delete':
                n = int(cmd[1]) if len(cmd) > 1 else 1
                remote.set_command("delete", DeleteCommand(doc, n))
                remote.press_button("delete")
            elif cmd[0] == 'move':
                pos = int(cmd[1]) if len(cmd) > 1 else 0
                remote.set_command("move", MoveCursorCommand(doc, pos))
                remote.press_button("move")
            elif cmd[0] == 'undo':
                remote.press_undo()
            elif cmd[0] == 'show':
                print(f"Document: {doc}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()