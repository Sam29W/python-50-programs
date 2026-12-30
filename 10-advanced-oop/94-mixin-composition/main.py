"""
Mixin Composition - Code Reuse Through Multiple Inheritance

Mixins are classes that provide reusable functionality to other classes
without being designed to stand alone. They're composed into classes
to add specific behaviors.
"""

from typing: Any, List, Dict, Optional, Callable, Type, TypeVar
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
import time
import json
import threading
import functools


# Basic Mixins
class Loggable:
    """Mixin that adds logging capability."""

    def log(self, message: str, level: str = "INFO") -> None:
        print(f"[{level}] {self.__class__.__name__}: {message}")

    def debug(self, message: str) -> None:
        self.log(message, "DEBUG")

    def info(self, message: str) -> None:
        self.log(message, "INFO")

    def warning(self, message: str) -> None:
        self.log(message, "WARNING")

    def error(self, message: str) -> None:
        self.log(message, "ERROR")


class Serializable:
    """Mixin that adds serialization capability."""

    def to_dict(self) -> Dict:
        return {k: v for k, v in self.__dict__.items() if not k.startswith('_')}

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), default=str)

    @classmethod
    def from_json(cls, json_str: str):
        data = json.loads(json_str)
        return cls(**data)


class Comparable:
    """Mixin that adds comparison capability."""

    def __eq__(self, other) -> bool:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.__dict__ == other.__dict__

    def __lt__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return str(self) < str(other)

    def __le__(self, other):
        return self == other or self < other

    def __gt__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return not (self <= other)

    def __ge__(self, other):
        return not (self < other)


class Timestamped:
    """Mixin that adds automatic timestamps."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.created_at = time.time()
        self.updated_at = time.time()

    def touch(self):
        self.updated_at = time.time()


class Validatable:
    """Mixin that adds validation capability."""

    _validators: List[Callable] = []

    def add_validator(self, validator: Callable[[], bool]):
        self._validators.append(validator)

    def validate(self) -> bool:
        return all(validator() for validator in self._validators)

    def assert_valid(self):
        if not self.validate():
            raise ValueError(f"Validation failed for {self.__class__.__name__}")


# Composed Classes
class BaseEntity(Loggable, Serializable, Comparable, Timestamped, Validatable):
    """Base entity with all mixins."""

    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name
        super().__init__()

    def __str__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name})"


class User(BaseEntity):
    def __init__(self, id: int, name: str, email: str):
        super().__init__(id, name)
        self.email = email
        self.add_validator(lambda: "@" in self.email)


class Product(BaseEntity):
    def __init__(self, id: int, name: str, price: float):
        super().__init__(id, name)
        self.price = price
        self.add_validator(lambda: self.price > 0)


# Mixin for Caching
class Cached:
    """Mixin that adds method result caching."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._cache: Dict[str, Any] = {}

    def cached_method(self, key: str, func: Callable, *args, **kwargs):
        if key not in self._cache:
            self._cache[key] = func(*args, **kwargs)
        return self._cache[key]

    def clear_cache(self):
        self._cache.clear()


# Mixin for Thread Safety
class ThreadSafe:
    """Mixin that adds thread safety."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._lock = threading.RLock()

    def synchronized(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            with self._lock:
                return func(*args, **kwargs)
        return wrapper


# Mixin for Event Emission
class EventEmitterMixin:
    """Mixin that adds event emission capability."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._listeners: Dict[str, List[Callable]] = {}

    def on(self, event: str, callback: Callable):
        if event not in self._listeners:
            self._listeners[event] = []
        self._listeners[event].append(callback)

    def off(self, event: str, callback: Callable):
        if event in self._listeners:
            self._listeners[event].remove(callback)

    def emit(self, event: str, *args, **kwargs):
        for callback in self._listeners.get(event, []):
            try:
                callback(*args, **kwargs)
            except Exception as e:
                print(f"Listener error: {e}")


# Mixin for State Machine
class StatefulMixin:
    """Mixin that adds state machine capability."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._state = "initial"
        self._transitions: Dict[str, List[str]] = {}

    def add_transition(self, from_state: str, to_state: str):
        if from_state not in self._transitions:
            self._transitions[from_state] = []
        self._transitions[from_state].append(to_state)

    def can_transition(self, to_state: str) -> bool:
        return to_state in self._transitions.get(self._state, [])

    def transition(self, to_state: str) -> bool:
        if self.can_transition(to_state):
            old_state = self._state
            self._state = to_state
            print(f"State changed: {old_state} -> {to_state}")
            return True
        return False


# Mixin for Configuration
class Configurable:
    """Mixin that adds configuration management."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._config: Dict[str, Any] = {}

    def configure(self, **kwargs):
        self._config.update(kwargs)

    def get_config(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    def get_all_config(self) -> Dict:
        return self._config.copy()


# Mixin for Database Operations
class DatabaseMixin:
    """Mixin that adds database-like operations."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._data: Dict[int, Any] = {}
        self._next_id = 1

    def create(self, **kwargs) -> int:
        id = self._next_id
        self._next_id += 1
        self._data[id] = kwargs
        return id

    def read(self, id: int) -> Optional[Dict]:
        return self._data.get(id)

    def update(self, id: int, **kwargs) -> bool:
        if id in self._data:
            self._data[id].update(kwargs)
            return True
        return False

    def delete(self, id: int) -> bool:
        if id in self._data:
            del self._data[id]
            return True
        return False

    def list_all(self) -> List[Dict]:
        return list(self._data.values())


# Complex Composition Example
class AdvancedUser(
    Loggable,
    Serializable,
    Timestamped,
    Validatable,
    EventEmitterMixin,
    StatefulMixin,
    Configurable,
    Cached,
    ThreadSafe,
    DatabaseMixin
):
    """User with all mixins composed."""

    def __init__(self, id: int, name: str, email: str):
        self.id = id
        self.name = name
        self.email = email

        # Initialize all mixins
        Loggable.__init__(self)
        Serializable.__init__(self)
        Timestamped.__init__(self)
        Validatable.__init__(self)
        EventEmitterMixin.__init__(self)
        StatefulMixin.__init__(self)
        Configurable.__init__(self)
        Cached.__init__(self)
        ThreadSafe.__init__(self)
        DatabaseMixin.__init__(self)

        self.add_validator(lambda: "@" in self.email)
        self.add_transition("pending", "active")
        self.add_transition("active", "suspended")
        self.add_transition("suspended", "active")
        self.configure(timezone="UTC", notifications=True)

    @ThreadSafe().synchronized
    def update_email(self, new_email: str):
        old_email = self.email
        self.email = new_email
        self.touch()
        self.emit("email_changed", old_email, new_email)

    def activate(self):
        if self.transition("active"):
            self.info("User activated")

    def suspend(self):
        if self.transition("suspended"):
            self.warning("User suspended")


# Mixin Order Resolution
class MixinA:
    def method(self):
        return "A"

class MixinB:
    def method(self):
        return "B"

class MixinC:
    def method(self):
        return "C"


class ComposedABC(MixinA, MixinB, MixinC):
    pass


class ComposedCBA(MixinC, MixinB, MixinA):
    pass


# Mixin with Abstract Methods
class PluginMixin(ABC):
    """Abstract mixin that requires implementation."""

    @abstractmethod
    def plugin_name(self) -> str:
        pass

    @abstractmethod
    def plugin_version(self) -> str:
        pass

    def get_info(self) -> str:
        return f"{self.plugin_name()} v{self.plugin_version()}"


class ConcretePlugin(PluginMixin):
    def plugin_name(self) -> str:
        return "MyPlugin"

    def plugin_version(self) -> str:
        return "1.0.0"


# Mixin for Dependency Injection
class InjectorMixin:
    """Mixin that provides simple dependency injection."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._dependencies: Dict[str, Any] = {}

    def inject(self, name: str, dependency: Any):
        self._dependencies[name] = dependency

    def get_dependency(self, name: str) -> Any:
        return self._dependencies.get(name)

    def __getattr__(self, name):
        if name in self._dependencies:
            return self._dependencies[name]
        raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{name}'")


class ServiceWithDI(InjectorMixin):
    def __init__(self):
        super().__init__()
        self.inject("database", "PostgreSQL")
        self.inject("cache", "Redis")

    def do_work(self):
        return f"Using {self.database} and {self.cache}"


# Mixin Conflict Resolution
class Base:
    def greet(self):
        return "Base"

class MixinX:
    def greet(self):
        return "MixinX"

class MixinY:
    def greet(self):
        return "MixinY"


class Resolved(MixinX, MixinY, Base):
    def greet(self):
        # Explicitly choose which mixin's method to use
        return MixinX.greet(self) + " + " + MixinY.greet(self)


def demo_basic_mixins():
    print("--- Basic Mixin Composition ---")

    user = User(1, "Alice", "alice@example.com")
    print(f"User: {user}")
    print(f"JSON: {user.to_json()}")
    print(f"Created: {user.created_at}")
    print(f"Equal to self: {user == user}")

    product = Product(2, "Laptop", 999.99)
    print(f"Product: {product}")


def demo_caching():
    print("\n--- Caching Mixin ---")

    class Calculator(Cached):
        def fibonacci(self, n: int) -> int:
            return self.cached_method(f"fib_{n}", self._compute_fib, n)

        def _compute_fib(self, n: int) -> int:
            if n <= 1:
                return n
            return self.fibonacci(n-1) + self.fibonacci(n-2)

    calc = Calculator()
    print(f"Fib(10): {calc.fibonacci(10)}")
    print(f"Fib(10) again (cached): {calc.fibonacci(10)}")


def demo_thread_safe():
    print("\n--- Thread Safe Mixin ---")

    class Counter(ThreadSafe):
        def __init__(self):
            super().__init__()
            self.count = 0

        @ThreadSafe().synchronized
        def increment(self):
            self.count += 1
            return self.count

    counter = Counter()

    def worker():
        for _ in range(100):
            counter.increment()

    import threading
    threads = [threading.Thread(target=worker) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Final count: {counter.count}")


def demo_events():
    print("\n--- Event Emitter Mixin ---")

    class Button(EventEmitterMixin):
        def __init__(self, label: str):
            super().__init__()
            self.label = label

        def click(self):
            self.emit("click", self.label)

    button = Button("Submit")
    button.on("click", lambda label: print(f"Button '{label}' clicked!"))
    button.on("click", lambda label: print(f"Processing {label}..."))

    button.click()


def demo_state_machine():
    print("\n--- State Machine Mixin ---")

    class Order(StatefulMixin):
        def __init__(self, order_id: str):
            super().__init__()
            self.order_id = order_id
            self.add_transition("pending", "confirmed")
            self.add_transition("confirmed", "shipped")
            self.add_transition("shipped", "delivered")
            self.add_transition("confirmed", "cancelled")

    order = Order("ORD-001")
    print(f"Initial state: {order._state}")

    order.transition("confirmed")
    order.transition("shipped")
    order.transition("delivered")

    # Invalid transition
    order.transition("pending")


def demo_configurable():
    print("\n--- Configurable Mixin ---")

    class App(Configurable):
        def __init__(self):
            super().__init__()
            self.configure(debug=True, max_connections=100)

    app = App()
    print(f"Debug: {app.get_config('debug')}")
    print(f"Max connections: {app.get_config('max_connections')}")
    print(f"Timeout (default): {app.get_config('timeout', 30)}")


def demo_dependency_injection():
    print("\n--- Dependency Injection Mixin ---")

    service = ServiceWithDI()
    print(f"Service: {service.do_work()}")


def demo_mixin_order():
    print("\n--- Mixin Order Resolution (MRO) ---")

    print(f"ComposedABC MRO: {[c.__name__ for c in ComposedABC.__mro__]}")
    print(f"ComposedABC.method(): {ComposedABC().method()}")
    print(f"ComposedCBA MRO: {[c.__name__ for c in ComposedCBA.__mro__]}")
    print(f"ComposedCBA.method(): {ComposedCBA().method()}")

    resolved = Resolved()
    print(f"Resolved.greet(): {resolved.greet()}")


def demo_plugin():
    print("\n--- Abstract Mixin ---")

    plugin = ConcretePlugin()
    print(f"Plugin info: {plugin.get_info()}")


def demo_di():
    print("\n--- Dependency Injection ---")

    service = ServiceWithDI()
    print(service.do_work())


def main():
    print("=" * 60)
    print("MIXIN COMPOSITION")
    print("=" * 60)

    demo_basic_mixins()
    demo_caching()
    demo_thread_safe()
    demo_events()
    demo_state_machine()
    demo_configurable()
    demo_dependency_injection()
    demo_mixin_order()
    demo_plugin()
    demo_di()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try mixin (or press Enter to skip):")
    try:
        class TestClass(Loggable, Serializable):
            def __init__(self, value):
                self.value = value
                Loggable.__init__(self)
                Serializable.__init__(self)

        obj = TestClass(42)

        while True:
            print("\nCommands:")
            print("  log level msg - log message")
            print("  json - to_json")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'log':
                level = cmd[1]
                msg = ' '.join(cmd[2:])
                getattr(obj, level.lower())(msg)
            elif cmd[0] == 'json':
                print(obj.to_json())
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()