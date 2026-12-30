"""
Abstract Base Classes (ABC) - Interface Enforcement

Abstract Base Classes define interfaces that concrete classes must implement.
They provide a way to define contracts for classes in Python.
"""

from abc import ABC, abstractmethod, abstractproperty, abstractclassmethod, abstractstaticmethod
from typing: Any, List, Dict, Optional, Generic, TypeVar, Protocol
from dataclasses import dataclass
import abc


# Basic Abstract Base Class
class Shape(ABC):
    """Abstract base class for shapes."""

    @abstractmethod
    def area(self) -> float:
        """Calculate area of shape."""
        pass

    @abstractmethod
    def perimeter(self) -> float:
        """Calculate perimeter of shape."""
        pass

    def describe(self) -> str:
        """Non-abstract method (concrete)."""
        return f"{self.__class__.__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        import math
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        import math
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


class Triangle(Shape):
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        # Heron's formula
        s = (self.a + self.b + self.c) / 2
        import math
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self) -> float:
        return self.a + self.b + self.c


# Abstract Properties
class Configurable(ABC):
    """Class with abstract properties."""

    @property
    @abstractmethod
    def config_name(self) -> str:
        pass

    @property
    @abstractmethod
    def version(self) -> str:
        pass

    def get_info(self) -> str:
        return f"{self.config_name} v{self.version}"


class DatabaseConfig(Configurable):
    def __init__(self, host: str, port: int):
        self._host = host
        self._port = port

    @property
    def config_name(self) -> str:
        return "database"

    @property
    def version(self) -> str:
        return "1.0"

    @property
    def connection_string(self) -> str:
        return f"host={self._host} port={self._port}"


# Abstract Class Methods
class Factory(ABC):
    """Abstract factory with class methods."""

    @classmethod
    @abstractmethod
    def create_default(cls) -> 'Factory':
        pass

    @classmethod
    @abstractmethod
    def create_from_config(cls, config: Dict) -> 'Factory':
        pass

    @abstractmethod
    def produce(self) -> str:
        pass


class ConcreteFactory(Factory):
    def __init__(self, name: str):
        self.name = name

    @classmethod
    def create_default(cls) -> 'ConcreteFactory':
        return cls("default")

    @classmethod
    def create_from_config(cls, config: Dict) -> 'ConcreteFactory':
        return cls(config.get("name", "configured"))

    def produce(self) -> str:
        return f"Produced by {self.name}"


# Abstract Static Methods
class Validator(ABC):
    @staticmethod
    @abstractmethod
    def validate(data: Any) -> bool:
        pass

    @staticmethod
    @abstractmethod
    def get_rules() -> List[str]:
        pass


class EmailValidator(Validator):
    @staticmethod
    def validate(data: Any) -> bool:
        if not isinstance(data, str):
            return False
        return "@" in data and "." in data.split("@")[-1]

    @staticmethod
    def get_rules() -> List[str]:
        return ["Must contain @", "Must have domain"]


class PhoneValidator(Validator):
    @staticmethod
    def validate(data: Any) -> bool:
        if not isinstance(data, str):
            return False
        return data.isdigit() and len(data) >= 10

    @staticmethod
    def get_rules() -> List[str]:
        return ["Must be digits", "Minimum 10 digits"]


# ABC with Registration (Virtual Subclasses)
class Plugin(ABC):
    """Plugin interface with registration."""

    _plugins: Dict[str, Type['Plugin']] = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if hasattr(cls, 'PLUGIN_NAME'):
            Plugin._plugins[cls.PLUGIN_NAME] = cls

    @abstractmethod
    def execute(self, data: Any) -> Any:
        pass

    @classmethod
    def get_plugin(cls, name: str) -> Type['Plugin']:
        return cls._plugins.get(name)

    @classmethod
    def list_plugins(cls) -> List[str]:
        return list(cls._plugins.keys())


class ImagePlugin(Plugin):
    PLUGIN_NAME = "image"

    def execute(self, data: Any) -> Any:
        return f"Processed image: {data}"


class TextPlugin(Plugin):
    PLUGIN_NAME = "text"

    def execute(self, data: Any) -> Any:
        return f"Processed text: {data}"


# Protocol-based Structural Subtyping (Python 3.8+)
class Drawable(Protocol):
    """Protocol for drawable objects."""

    def draw(self) -> str:
        ...


class CircleDrawable:
    def __init__(self, radius: float):
        self.radius = radius

    def draw(self) -> str:
        return f"Drawing circle with radius {self.radius}"


class SquareDrawable:
    def __init__(self, side: float):
        self.side = side

    def draw(self) -> str:
        return f"Drawing square with side {self.side}"


def draw_all(drawables: List[Drawable]) -> None:
    for d in drawables:
        print(d.draw())


# Generic Abstract Base Class
T = TypeVar('T')

class Repository(ABC, Generic[T]):
    """Generic repository pattern."""

    @abstractmethod
    def add(self, item: T) -> None:
        pass

    @abstractmethod
    def get(self, id: int) -> Optional[T]:
        pass

    @abstractmethod
    def list_all(self) -> List[T]:
        pass


@dataclass
class User:
    id: int
    name: str
    email: str


class UserRepository(Repository[User]):
    def __init__(self):
        self._users: Dict[int, User] = {}
        self._next_id = 1

    def add(self, user: User) -> None:
        if user.id == 0:
            user.id = self._next_id
            self._next_id += 1
        self._users[user.id] = user

    def get(self, id: int) -> Optional[User]:
        return self._users.get(id)

    def list_all(self) -> List[User]:
        return list(self._users.values())


# ABC with Multiple Inheritance
class Serializable(ABC):
    @abstractmethod
    def to_json(self) -> str:
        pass

    @classmethod
    @abstractmethod
    def from_json(cls, json_str: str) -> 'Serializable':
        pass


class Comparable(ABC):
    @abstractmethod
    def compare_to(self, other: 'Comparable') -> int:
        pass


class DataRecord(Serializable, Comparable):
    def __init__(self, id: int, data: str):
        self.id = id
        self.data = data

    def to_json(self) -> str:
        import json
        return json.dumps({"id": self.id, "data": self.data})

    @classmethod
    def from_json(cls, json_str: str) -> 'DataRecord':
        import json
        data = json.loads(json_str)
        return cls(data["id"], data["data"])

    def compare_to(self, other: 'DataRecord') -> int:
        if not isinstance(other, DataRecord):
            return -1
        return self.id - other.id


# ABC with Mixin
class Loggable:
    """Mixin for logging."""

    def log(self, message: str) -> None:
        print(f"[{self.__class__.__name__}] {message}")


class ServiceBase(ABC, Loggable):
    """Abstract service with logging mixin."""

    @abstractmethod
    def start(self) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    def restart(self) -> None:
        self.log("Restarting...")
        self.stop()
        self.start()


class WebService(ServiceBase):
    def __init__(self, port: int):
        self.port = port
        self.running = False

    def start(self) -> None:
        self.running = True
        self.log(f"Started on port {self.port}")

    def stop(self) -> None:
        self.running = False
        self.log("Stopped")


# Abstract Context Manager
class ResourceManager(ABC):
    """Abstract context manager."""

    @abstractmethod
    def __enter__(self):
        pass

    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass


class FileManager(ResourceManager):
    def __init__(self, filename: str, mode: str):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        return False


# Abstract Iterator
class DataIterator(ABC):
    @abstractmethod
    def __iter__(self):
        pass

    @abstractmethod
    def __next__(self):
        pass


class RangeIterator(DataIterator):
    def __init__(self, start: int, end: int):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value


def demo_basic_abc():
    print("--- Basic ABC ---")

    shapes = [
        Circle(5),
        Rectangle(4, 6),
        Triangle(3, 4, 5)
    ]

    for shape in shapes:
        print(shape.describe())

    # Try to instantiate abstract class
    try:
        shape = Shape()
    except TypeError as e:
        print(f"Cannot instantiate ABC: {e}")


def demo_abstract_properties():
    print("\n--- Abstract Properties ---")

    config = DatabaseConfig("localhost", 5432)
    print(f"Info: {config.get_info()}")
    print(f"Connection: {config.connection_string}")


def demo_abstract_class_methods():
    print("\n--- Abstract Class Methods ---")

    factory1 = ConcreteFactory.create_default()
    factory2 = ConcreteFactory.create_from_config({"name": "custom"})

    print(f"Default: {factory1.produce()}")
    print(f"Configured: {factory2.produce()}")


def demo_abstract_static_methods():
    print("\n--- Abstract Static Methods ---")

    validators = [EmailValidator, PhoneValidator]

    test_data = ["test@example.com", "1234567890", "invalid"]

    for validator in validators:
        print(f"\n{validator.__name__}:")
        for data in test_data:
            result = validator.validate(data)
            print(f"  {data}: {result}")
        print(f"  Rules: {validator.get_rules()}")


def demo_virtual_subclasses():
    print("\n--- Virtual Subclasses (Registration) ---")

    print(f"Available plugins: {Plugin.list_plugins()}")

    image_plugin = Plugin.get_plugin("image")()
    text_plugin = Plugin.get_plugin("text")()

    print(f"Image: {image_plugin.execute('photo.jpg')}")
    print(f"Text: {text_plugin.execute('document.txt')}")


def demo_protocols():
    print("\n--- Protocols (Structural Subtyping) ---")

    drawables = [
        CircleDrawable(5),
        SquareDrawable(10),
        CircleDrawable(3)
    ]

    draw_all(drawables)

    # Check protocol compliance
    print(f"CircleDrawable is Drawable: {isinstance(CircleDrawable(1), Drawable)}")
    print(f"String is Drawable: {isinstance('test', Drawable)}")


def demo_generic_abc():
    print("\n--- Generic ABC ---")

    repo = UserRepository()
    repo.add(User(0, "Alice", "alice@example.com"))
    repo.add(User(0, "Bob", "bob@example.com"))

    user = repo.get(1)
    print(f"User: {user.name}, {user.email}")

    all_users = repo.list_all()
    print(f"All users: {[u.name for u in all_users]}")


def demo_multiple_inheritance():
    print("\n--- Multiple Inheritance ABC ---")

    service = WebService(8080)
    service.start()
    service.restart()
    service.stop()


def demo_context_manager_abc():
    print("\n--- Abstract Context Manager ---")

    with FileManager("test.txt", "w") as f:
        f.write("Hello from ABC!")

    print("File written and closed automatically")


def demo_iterator_abc():
    print("\n--- Abstract Iterator ---")

    iterator = RangeIterator(1, 5)
    print(f"Range: {list(iterator)}")


def main():
    print("=" * 60)
    print("ABSTRACT BASE CLASSES")
    print("=" * 60)

    demo_basic_abc()
    demo_abstract_properties()
    demo_abstract_class_methods()
    demo_abstract_static_methods()
    demo_virtual_subclasses()
    demo_protocols()
    demo_generic_abc()
    demo_multiple_inheritance()
    demo_context_manager_abc()
    demo_iterator_abc()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try ABC (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  shape type params - create shape")
            print("  plugin name - get plugin")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'shape':
                if cmd[1] == 'circle':
                    shape = Circle(float(cmd[2]))
                elif cmd[1] == 'rect':
                    shape = Rectangle(float(cmd[2]), float(cmd[3]))
                else:
                    print("Unknown shape")
                    continue
                print(shape.describe())
            elif cmd[0] == 'plugin':
                name = cmd[1]
                plugin_class = Plugin.get_plugin(name)
                if plugin_class:
                    print(plugin_class().execute("test"))
                else:
                    print(f"Plugin {name} not found")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()