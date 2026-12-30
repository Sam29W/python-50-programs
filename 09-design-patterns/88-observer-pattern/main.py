"""
Observer Pattern - Event Notification

The Observer pattern defines a one-to-many dependency between objects so that
when one object changes state, all its dependents are notified automatically.
"""

from abc import ABC, abstractmethod
from typing: List, Dict, Callable, Any, Optional
from dataclasses import dataclass, field
from enum import Enum
import threading
import time
import weakref


# Observer Interface
class Observer(ABC):
    @abstractmethod
    def update(self, event: str, data: Any) -> None:
        pass


# Subject (Observable)
class Subject:
    """Base class for observable objects."""

    def __init__(self):
        self._observers: List[Observer] = []
        self._lock = threading.Lock()

    def attach(self, observer: Observer) -> None:
        with self._lock:
            if observer not in self._observers:
                self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        with self._lock:
            if observer in self._observers:
                self._observers.remove(observer)

    def notify(self, event: str, data: Any = None) -> None:
        with self._lock:
            observers = self._observers.copy()

        for observer in observers:
            try:
                observer.update(event, data)
            except Exception as e:
                print(f"Observer error: {e}")


# Concrete Subject
class Stock(Subject):
    """Stock price observable."""

    def __init__(self, symbol: str, price: float):
        super().__init__()
        self.symbol = symbol
        self._price = price

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        old_price = self._price
        self._price = value
        self.notify("price_changed", {
            "symbol": self.symbol,
            "old_price": old_price,
            "new_price": value,
            "change": value - old_price
        })


# Concrete Observers
class PriceAlert(Observer):
    """Alert when price crosses threshold."""

    def __init__(self, threshold: float, alert_type: str = "above"):
        self.threshold = threshold
        self.alert_type = alert_type  # "above" or "below"

    def update(self, event: str, data: Any) -> None:
        if event == "price_changed":
            price = data["new_price"]
            if self.alert_type == "above" and price > self.threshold:
                print(f"🚨 ALERT: {data['symbol']} rose above ${self.threshold:.2f} (now ${price:.2f})")
            elif self.alert_type == "below" and price < self.threshold:
                print(f"🚨 ALERT: {data['symbol']} fell below ${self.threshold:.2f} (now ${price:.2f})")


class PriceLogger(Observer):
    """Log price changes."""

    def __init__(self):
        self.history: List[Dict] = []

    def update(self, event: str, data: Any) -> None:
        if event == "price_changed":
            self.history.append(data)
            print(f"📊 LOG: {data['symbol']} ${data['old_price']:.2f} -> ${data['new_price']:.2f} ({data['change']:+.2f})")


class MovingAverage(Observer):
    """Calculate moving average."""

    def __init__(self, window: int = 5):
        self.window = window
        self.prices: List[float] = []

    def update(self, event: str, data: Any) -> None:
        if event == "price_changed":
            self.prices.append(data["new_price"])
            if len(self.prices) > self.window:
                self.prices.pop(0)

            if len(self.prices) == self.window:
                avg = sum(self.prices) / self.window
                print(f"📈 MA({self.window}) for {data['symbol']}: ${avg:.2f}")


# Weak Reference Observer (prevents memory leaks)
class WeakObserver:
    """Observer using weak references."""

    def __init__(self):
        self._observers = weakref.WeakSet()

    def attach(self, observer: Observer) -> None:
        self._observers.add(observer)

    def detach(self, observer: Observer) -> None:
        self._observers.discard(observer)

    def notify(self, event: str, data: Any) -> None:
        for observer in list(self._observers):
            try:
                observer.update(event, data)
            except ReferenceError:
                self._observers.discard(observer)
            except Exception as e:
                print(f"Observer error: {e}")


# Event System with Multiple Event Types
class EventEmitter:
    """Event emitter with multiple event types."""

    def __init__(self):
        self._listeners: Dict[str, List[Callable]] = {}
        self._lock = threading.Lock()

    def on(self, event: str, callback: Callable) -> None:
        with self._lock:
            if event not in self._listeners:
                self._listeners[event] = []
            self._listeners[event].append(callback)

    def off(self, event: str, callback: Callable) -> None:
        with self._lock:
            if event in self._listeners:
                self._listeners[event].remove(callback)

    def emit(self, event: str, *args, **kwargs) -> None:
        with self._lock:
            listeners = self._listeners.get(event, []).copy()

        for listener in listeners:
            try:
                listener(*args, **kwargs)
            except Exception as e:
                print(f"Listener error: {e}")

    def once(self, event: str, callback: Callable) -> None:
        def wrapper(*args, **kwargs):
            callback(*args, **kwargs)
            self.off(event, wrapper)
        self.on(event, wrapper)


# Property Observable
class ObservableProperty:
    """Observable property descriptor."""

    def __init__(self, initial_value: Any = None):
        self._value = initial_value
        self._callbacks: List[Callable] = []

    def __get__(self, obj, objtype=None):
        return self._value

    def __set__(self, obj, value):
        old_value = self._value
        self._value = value
        for callback in self._callbacks:
            try:
                callback(old_value, value)
            except Exception as e:
                print(f"Callback error: {e}")

    def observe(self, callback: Callable) -> None:
        self._callbacks.append(callback)

    def unobserve(self, callback: Callable) -> None:
        if callback in self._callbacks:
            self._callbacks.remove(callback)


class Person:
    """Class with observable properties."""

    age = ObservableProperty(0)
    name = ObservableProperty("")

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age


# Async Observer Pattern
import asyncio

class AsyncEventEmitter:
    """Async event emitter."""

    def __init__(self):
        self._listeners: Dict[str, List[Callable]] = {}

    def on(self, event: str, callback: Callable) -> None:
        if event not in self._listeners:
            self._listeners[event] = []
        self._listeners[event].append(callback)

    async def emit(self, event: str, *args, **kwargs) -> None:
        listeners = self._listeners.get(event, []).copy()

        for listener in listeners:
            try:
                if asyncio.iscoroutinefunction(listener):
                    await listener(*args, **kwargs)
                else:
                    listener(*args, **kwargs)
            except Exception as e:
                print(f"Listener error: {e}")


# Observer with Filtering
class FilteredObserver(Observer):
    """Observer that only reacts to filtered events."""

    def __init__(self, observer: Observer, filter_func: Callable[[str, Any], bool]):
        self._observer = observer
        self._filter = filter_func

    def update(self, event: str, data: Any) -> None:
        if self._filter(event, data):
            self._observer.update(event, data)


# Example: Chat Application
class ChatRoom(Subject):
    """Chat room with message broadcasting."""

    def __init__(self, name: str):
        super().__init__()
        self.name = name
        self.messages: List[Dict] = []

    def send_message(self, user: str, message: str) -> None:
        msg_data = {
            "room": self.name,
            "user": user,
            "message": message,
            "timestamp": time.time()
        }
        self.messages.append(msg_data)
        self.notify("new_message", msg_data)

    def get_history(self, limit: int = 50) -> List[Dict]:
        return self.messages[-limit:]


class User(Observer):
    """Chat user."""

    def __init__(self, name: str):
        self.name = name
        self.rooms: List[ChatRoom] = []

    def join(self, room: ChatRoom) -> None:
        room.attach(self)
        self.rooms.append(room)
        print(f"{self.name} joined {room.name}")

    def leave(self, room: ChatRoom) -> None:
        room.detach(self)
        self.rooms.remove(room)
        print(f"{self.name} left {room.name}")

    def send(self, room: ChatRoom, message: str) -> None:
        room.send_message(self.name, message)

    def update(self, event: str, data: Any) -> None:
        if event == "new_message" and data["user"] != self.name:
            print(f"[{self.name}] {data['user']}: {data['message']}")


def demo_stock_market():
    print("--- Stock Market Observer ---")

    # Create stock
    stock = Stock("AAPL", 150.00)

    # Create observers
    alert_high = PriceAlert(155.00, "above")
    alert_low = PriceAlert(145.00, "below")
    logger = PriceLogger()
    ma = MovingAverage(3)

    # Attach observers
    stock.attach(alert_high)
    stock.attach(alert_low)
    stock.attach(logger)
    stock.attach(ma)

    # Simulate price changes
    prices = [150.00, 152.50, 154.00, 156.00, 153.50, 157.00, 144.00, 146.00]

    for price in prices:
        stock.price = price
        time.sleep(0.1)


def demo_event_emitter():
    print("\n--- Event Emitter ---")

    emitter = EventEmitter()

    # Regular listeners
    emitter.on("user_login", lambda user: print(f"User logged in: {user}"))
    emitter.on("user_login", lambda user: print(f"Welcome, {user}!"))

    # One-time listener
    emitter.once("user_register", lambda user: print(f"New user registered: {user}"))

    emitter.emit("user_login", "Alice")
    emitter.emit("user_login", "Bob")
    emitter.emit("user_register", "Charlie")
    emitter.emit("user_register", "David")  # Won't trigger once listener


def demo_observable_properties():
    print("\n--- Observable Properties ---")

    person = Person("Alice", 25)

    # Observe property changes
    def on_age_change(old, new):
        print(f"Age changed: {old} -> {new}")
        if new >= 18:
            print("  Now an adult!")

    def on_name_change(old, new):
        print(f"Name changed: {old} -> {new}")

    person.age.observe(on_age_change)
    person.name.observe(on_name_change)

    person.age = 17
    person.age = 18
    person.name = "Alice Smith"


def demo_chat_room():
    print("\n--- Chat Room ---")

    room = ChatRoom("General")

    alice = User("Alice")
    bob = User("Bob")
    charlie = User("Charlie")

    alice.join(room)
    bob.join(room)
    charlie.join(room)

    alice.send(room, "Hello everyone!")
    bob.send(room, "Hi Alice!")
    charlie.send(room, "Hey there!")

    alice.leave(room)
    bob.send(room, "Alice left?")


def demo_filtered_observer():
    print("\n--- Filtered Observer ---")

    stock = Stock("GOOGL", 2800.00)

    # Logger that only logs significant changes (> 1%)
    def significant_change(event, data):
        if event == "price_changed":
            change_pct = abs(data["change"]) / data["old_price"]
            return change_pct > 0.01  # > 1%
        return False

    logger = PriceLogger()
    filtered = FilteredObserver(logger, significant_change)
    stock.attach(filtered)

    stock.price = 2805.00  # Small change - won't log
    stock.price = 2850.00  # Large change - will log


def demo_async_observer():
    print("\n--- Async Observer ---")

    async def async_listener(data):
        await asyncio.sleep(0.01)
        print(f"Async received: {data}")

    async def demo():
        emitter = AsyncEventEmitter()
        emitter.on("data", async_listener)

        for i in range(5):
            await emitter.emit("data", f"Message {i}")

    asyncio.run(demo())


def main():
    print("=" * 60)
    print("OBSERVER PATTERN")
    print("=" * 60)

    demo_stock_market()
    demo_event_emitter()
    demo_observable_properties()
    demo_chat_room()
    demo_filtered_observer()
    demo_async_observer()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try observer (or press Enter to skip):")
    try:
        emitter = EventEmitter()

        while True:
            print("\nCommands:")
            print("  on event callback - register listener")
            print("  emit event data - emit event")
            print("  off event callback - remove listener")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'on':
                event = cmd[1]
                # Simple demo callback
                emitter.on(event, lambda d: print(f"Event {event}: {d}"))
                print(f"Listening to {event}")
            elif cmd[0] == 'emit':
                event = cmd[1]
                data = ' '.join(cmd[2:]) if len(cmd) > 2 else ""
                emitter.emit(event, data)
            elif cmd[0] == 'off':
                print("Off not implemented in demo")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()