"""
Descriptor Protocol - Attribute Access Customization

Descriptors are objects that define how attribute access is interpreted.
They implement __get__, __set__, and/or __delete__ methods.
"""

from typing: Any, Optional, Type, Dict, List
from dataclasses import dataclass
import weakref


# Basic Descriptors
class Descriptor:
    """Base descriptor class."""

    def __init__(self, name: str = None):
        self.name = name

    def __set_name__(self, owner, name):
        self.name = name
        self.private_name = f'_{name}'

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, None)

    def __set__(self, obj, value):
        setattr(obj, self.private_name, value)

    def __delete__(self, obj):
        delattr(obj, self.private_name)


# Typed Descriptor with Validation
class TypedDescriptor(Descriptor):
    """Descriptor with type validation."""

    def __init__(self, expected_type: Type, default: Any = None):
        super().__init__()
        self.expected_type = expected_type
        self.default = default

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, self.default)

    def __set__(self, obj, value):
        if not isinstance(value, self.expected_type):
            raise TypeError(
                f"{self.name} must be {self.expected_type.__name__}, got {type(value).__name__}"
            )
        setattr(obj, self.private_name, value)


# Range Descriptor
class RangeDescriptor(Descriptor):
    """Descriptor that validates numeric range."""

    def __init__(self, min_val: float = None, max_val: float = None):
        super().__init__()
        self.min_val = min_val
        self.max_val = max_val

    def __set__(self, obj, value):
        if not isinstance(value, (int, float)):
            raise TypeError(f"{self.name} must be numeric")

        if self.min_val is not None and value < self.min_val:
            raise ValueError(f"{self.name} must be >= {self.min_val}")

        if self.max_val is not None and value > self.max_val:
            raise ValueError(f"{self.name} must be <= {self.max_val}")

        setattr(obj, self.private_name, value)


# Lazy Descriptor (Computed on First Access)
class LazyDescriptor(Descriptor):
    """Descriptor that computes value lazily."""

    def __init__(self, factory: Callable):
        super().__init__()
        self.factory = factory

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self

        if not hasattr(obj, self.private_name):
            value = self.factory(obj)
            setattr(obj, self.private_name, value)

        return getattr(obj, self.private_name)


# Read-Only Descriptor
class ReadOnlyDescriptor(Descriptor):
    """Descriptor that only allows setting once."""

    def __set__(self, obj, value):
        if hasattr(obj, self.private_name):
            raise AttributeError(f"{self.name} is read-only")
        setattr(obj, self.private_name, value)


# Observable Descriptor
class ObservableDescriptor(Descriptor):
    """Descriptor that notifies on change."""

    def __init__(self, default: Any = None, on_change: Callable = None):
        super().__init__()
        self.default = default
        self.on_change = on_change

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, self.default)

    def __set__(self, obj, value):
        old_value = getattr(obj, self.private_name, self.default)
        setattr(obj, self.private_name, value)

        if self.on_change and old_value != value:
            self.on_change(obj, self.name, old_value, value)


# Cached Property Descriptor
class CachedProperty(Descriptor):
    """Descriptor that caches computed property."""

    def __init__(self, func: Callable):
        super().__init__()
        self.func = func
        self.__doc__ = func.__doc__

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self

        if not hasattr(obj, self.private_name):
            value = self.func(obj)
            setattr(obj, self.private_name, value)

        return getattr(obj, self.private_name)


# Weak Reference Descriptor (Prevents Circular Refs)
class WeakRefDescriptor(Descriptor):
    """Descriptor that stores weak references."""

    def __init__(self):
        super().__init__()
        self.refs = weakref.WeakKeyDictionary()

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return self.refs.get(obj)

    def __set__(self, obj, value):
        self.refs[obj] = value


# Descriptor for Unit Conversion
class UnitDescriptor(Descriptor):
    """Descriptor that converts units on get/set."""

    def __init__(self, unit: str = "metric", conversion: Dict = None):
        super().__init__()
        self.unit = unit
        self.conversion = conversion or {}

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self

        value = getattr(obj, self.private_name, 0)

        if self.unit == "imperial" and "to_imperial" in self.conversion:
            return self.conversion["to_imperial"](value)
        elif self.unit == "metric" and "to_metric" in self.conversion:
            return self.conversion["to_metric"](value)

        return value

    def __set__(self, obj, value):
        if self.unit == "imperial" and "to_metric" in self.conversion:
            value = self.conversion["to_metric"](value)
        elif self.unit == "metric" and "to_imperial" in self.conversion:
            value = self.conversion["to_imperial"](value)

        setattr(obj, self.private_name, value)


# Class using Descriptors
class Person:
    """Person class using various descriptors."""

    name = TypedDescriptor(str, "")
    age = RangeDescriptor(0, 150)
    email = TypedDescriptor(str, "")
    height_cm = UnitDescriptor("metric", {"to_imperial": lambda x: x / 2.54})
    weight_kg = UnitDescriptor("metric", {"to_imperial": lambda x: x / 0.453592})
    is_active = TypedDescriptor(bool, True)

    # Lazy computed property
    @LazyDescriptor
    def display_name(self):
        return f"{self.name} ({self.age} years)"

    # Read-only property
    created_at = ReadOnlyDescriptor()

    # Observable property
    _login_count = 0
    login_count = ObservableDescriptor(0, lambda obj, name, old, new:
        print(f"[OBSERVE] {name}: {old} -> {new}"))

    def __init__(self, name: str, age: int, email: str, height_cm: float, weight_kg: float):
        self.name = name
        self.age = age
        self.email = email
        self.height_cm = height_cm
        self.weight_kg = weight_kg
        self.created_at = "2024-01-01"

    def login(self):
        self.login_count += 1


# Descriptor for Database Field
class Field:
    """Database field descriptor."""

    def __init__(self, field_type: Type, primary_key: bool = False, nullable: bool = True, default: Any = None):
        self.field_type = field_type
        self.primary_key = primary_key
        self.nullable = nullable
        self.default = default

    def __set_name__(self, owner, name):
        self.name = name
        self.private_name = f'_{name}'

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, self.default)

    def __set__(self, obj, value):
        if value is None and not self.nullable:
            raise ValueError(f"{self.name} cannot be null")

        if value is not None and not isinstance(value, self.field_type):
            raise TypeError(f"{self.name} must be {self.field_type.__name__}")

        setattr(obj, self.private_name, value)


class User:
    """User model with database fields."""

    id = Field(int, primary_key=True, nullable=False)
    username = Field(str, nullable=False)
    email = Field(str, nullable=False)
    age = Field(int, nullable=True)
    is_active = Field(bool, default=True)

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def __repr__(self):
        return f"User({self.id}, {self.username})"


# Descriptor for API Client
class EndpointDescriptor(Descriptor):
    """Descriptor for API endpoints."""

    def __init__(self, path: str, method: str = "GET"):
        super().__init__()
        self.path = path
        self.method = method

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self

        # Return a callable that makes the API request
        def request(**kwargs):
            url = f"{obj.base_url}{self.path}"
            # In real implementation, would make HTTP request
            return {"url": url, "method": self.method, "params": kwargs}

        return request


class APIClient:
    users = EndpointDescriptor("/users", "GET")
    create_user = EndpointDescriptor("/users", "POST")
    user_by_id = EndpointDescriptor("/users/{id}", "GET")

    def __init__(self, base_url: str):
        self.base_url = base_url


# Metaclass to Collect Descriptors
class DescriptorMeta(type):
    """Metaclass that collects all descriptors in a class."""

    def __new__(mcs, name, bases, namespace):
        descriptors = {}
        for key, value in namespace.items():
            if isinstance(value, Descriptor):
                descriptors[key] = value

        cls = super().__new__(mcs, name, bases, namespace)
        cls._descriptors = descriptors
        return cls


class Model(metaclass=DescriptorMeta):
    """Base model with descriptor collection."""

    @classmethod
    def get_fields(cls) -> Dict:
        return cls._descriptors.copy()


class Product(Model):
    name = TypedDescriptor(str, "")
    price = RangeDescriptor(0, 1000000)
    sku = TypedDescriptor(str, "")
    in_stock = TypedDescriptor(bool, True)


def demo_basic_descriptors():
    print("--- Basic Descriptors ---")

    person = Person("Alice", 30, "alice@example.com", 165, 60)

    print(f"Name: {person.name}")
    print(f"Age: {person.age}")
    print(f"Email: {person.email}")
    print(f"Height (cm): {person.height_cm}")
    print(f"Height (inches): {person.height_cm}")
    print(f"Weight (kg): {person.weight_kg}")
    print(f"Weight (lbs): {person.weight_kg}")
    print(f"Display name: {person.display_name}")
    print(f"Created at: {person.created_at}")
    print(f"Login count: {person.login_count}")

    person.login()
    person.login()
    print(f"After login: {person.login_count}")

    # Test validation
    try:
        person.age = -5
    except ValueError as e:
        print(f"Validation error: {e}")

    try:
        person.name = 123
    except TypeError as e:
        print(f"Type error: {e}")


def demo_database_fields():
    print("\n--- Database Field Descriptors ---")

    user = User(id=1, username="alice", email="alice@example.com", age=30)
    print(f"User: {user}")
    print(f"ID: {user.id}")
    print(f"Username: {user.username}")
    print(f"Email: {user.email}")
    print(f"Age: {user.age}")
    print(f"Active: {user.is_active}")

    # Test validation
    try:
        user2 = User(username="bob")  # Missing email
    except ValueError as e:
        print(f"Validation error: {e}")

    try:
        user3 = User(username="charlie", email=123)  # Wrong type
    except TypeError as e:
        print(f"Type error: {e}")


def demo_api_descriptors():
    print("\n--- API Endpoint Descriptors ---")

    client = APIClient("https://api.example.com")

    # Access endpoints as callables
    users_endpoint = client.users
    print(f"Users endpoint: {users_endpoint()}")

    create_endpoint = client.create_user
    print(f"Create endpoint: {create_endpoint(name='Alice')}")

    user_endpoint = client.user_by_id
    print(f"User by ID: {user_endpoint()}")


def demo_model_descriptors():
    print("\n--- Model Descriptor Collection ---")

    print(f"Product fields: {list(Product.get_fields().keys())}")

    product = Product()
    product.name = "Laptop"
    product.price = 999.99
    product.sku = "LAP-001"
    product.in_stock = True

    print(f"Product: {product.name}, ${product.price}, SKU: {product.sku}, In Stock: {product.in_stock}")

    try:
        product.price = -100
    except ValueError as e:
        print(f"Validation error: {e}")


def demo_cached_property():
    print("\n--- Cached Property ---")

    class ExpensiveComputation:
        @CachedProperty
        def fibonacci_100(self):
            print("Computing...")
            a, b = 0, 1
            for _ in range(100):
                a, b = b, a + b
            return a

    obj = ExpensiveComputation()
    print(f"First access: {obj.fibonacci_100}")
    print(f"Second access (cached): {obj.fibonacci_100}")


def demo_weak_ref_descriptor():
    print("\n--- Weak Reference Descriptor ---")

    class Node:
        parent = WeakRefDescriptor()

        def __init__(self, name):
            self.name = name

    parent = Node("parent")
    child = Node("child")

    child.parent = parent
    print(f"Child's parent: {child.parent.name if child.parent else None}")

    # Parent can be garbage collected
    del parent
    import gc
    gc.collect()
    print(f"After GC, child's parent: {child.parent}")


def demo_readonly_observable():
    print("\n--- Read-Only and Observable ---")

    person = Person("Bob", 25, "bob@example.com", 180, 75)

    # Read-only test
    try:
        person.created_at = "2024-01-01"
    except AttributeError as e:
        print(f"Read-only error: {e}")

    # Observable test
    print("Logging in...")
    person.login()
    person.login()


def main():
    print("=" * 60)
    print("DESCRIPTOR PROTOCOL")
    print("=" * 60)

    demo_basic_descriptors()
    demo_database_fields()
    demo_api_descriptors()
    demo_model_descriptors()
    demo_cached_property()
    demo_weak_ref_descriptor()
    demo_readonly_observable()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try descriptor (or press Enter to skip):")
    try:
        class TestClass:
            value = TypedDescriptor(int, 0)
            name = TypedDescriptor(str, "")

        obj = TestClass()

        while True:
            print("\nCommands:")
            print("  set attr value - set attribute")
            print("  get attr - get attribute")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'set':
                attr, val = cmd[1], cmd[2]
                if attr == 'value':
                    val = int(val)
                setattr(obj, attr, val)
                print(f"Set {attr} = {val}")
            elif cmd[0] == 'get':
                attr = cmd[1]
                print(f"{attr} = {getattr(obj, attr)}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()