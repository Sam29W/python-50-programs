"""
Metaclass and Dynamic Classes - Advanced Python OOP

Metaclasses are classes whose instances are classes. They control class creation
and can modify class behavior dynamically.
"""

from typing: Any, Dict, List, Type, Callable, Optional
from abc import ABC, abstractmethod
import functools


# Basic Metaclass
class SimpleMeta(type):
    """Simple metaclass that adds a class attribute."""

    def __new__(mcs, name, bases, namespace):
        print(f"Creating class: {name}")
        cls = super().__new__(mcs, name, bases, namespace)
        cls.created_by_meta = True
        cls.creation_time = __import__('time').time()
        return cls


class Base(metaclass=SimpleMeta):
    pass


class Derived(Base):
    pass


# Metaclass for Validation
class ValidatedMeta(type):
    """Metaclass that validates class attributes."""

    def __new__(mcs, name, bases, namespace):
        # Check for required attributes
        if 'required_field' not in namespace:
            raise TypeError(f"{name} must define 'required_field'")

        # Validate type annotations
        for key, value in namespace.items():
            if key.startswith('__'):
                continue
            if isinstance(value, type) and issubclass(value, (int, str, float)):
                # This is a type annotation
                pass

        return super().__new__(mcs, name, bases, namespace)


class ValidatedClass(metaclass=ValidatedMeta):
    required_field = "value"
    name: str = "default"
    count: int = 0


# Metaclass for Singleton (Alternative)
class SingletonMeta(type):
    """Metaclass implementing singleton pattern."""

    _instances: Dict[Type, Any] = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Singleton(metaclass=SingletonMeta):
    def __init__(self):
        self.value = 42


# Metaclass for Registry
class RegistryMeta(type):
    """Metaclass that automatically registers subclasses."""

    _registry: Dict[str, Type] = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        if name != 'BasePlugin':
            mcs._registry[name] = cls
        return cls

    @classmethod
    def get_registry(mcs) -> Dict[str, Type]:
        return mcs._registry.copy()


class BasePlugin(metaclass=RegistryMeta):
    @abstractmethod
    def execute(self):
        pass


class PluginA(BasePlugin):
    def execute(self):
        return "Plugin A executing"


class PluginB(BasePlugin):
    def execute(self):
        return "Plugin B executing"


# Metaclass for Automatic Property Generation
class AutoPropertyMeta(type):
    """Metaclass that creates properties from annotated attributes."""

    def __new__(mcs, name, bases, namespace):
        annotations = namespace.get('__annotations__', {})

        for attr_name, attr_type in annotations.items():
            if not attr_name.startswith('_'):
                private_name = f'_{attr_name}'

                # Create getter
                def getter(self, name=private_name):
                    return getattr(self, name, None)

                # Create setter
                def setter(self, value, name=private_name):
                    if not isinstance(value, attr_type):
                        raise TypeError(f"{attr_name} must be {attr_type.__name__}")
                    setattr(self, name, value)

                # Create property
                namespace[attr_name] = property(getter, setter)

        return super().__new__(mcs, name, bases, namespace)


class AutoPropertyClass(metaclass=AutoPropertyMeta):
    name: str
    age: int
    email: str

    def __init__(self, name: str, age: int, email: str):
        self._name = name
        self._age = age
        self._email = email


# Metaclass for Method Wrapping
class TimingMeta(type):
    """Metaclass that wraps methods with timing."""

    def __new__(mcs, name, bases, namespace):
        for key, value in namespace.items():
            if callable(value) and not key.startswith('_'):
                @functools.wraps(value)
                def wrapper(self, *args, _func=value, **kwargs):
                    import time
                    start = time.time()
                    result = _func(self, *args, **kwargs)
                    elapsed = time.time() - start
                    print(f"[TIMING] {name}.{key} took {elapsed:.6f}s")
                    return result
                namespace[key] = wrapper
        return super().__new__(mcs, name, bases, namespace)


class TimedClass(metaclass=TimingMeta):
    def slow_method(self):
        time.sleep(0.01)
        return "done"

    def fast_method(self):
        return "quick"


# Metaclass for Abstract Base Class Enforcement
class StrictABCMeta(type):
    """Metaclass that enforces abstract method implementation."""

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)

        # Check abstract methods
        abstract_methods = set()
        for base in bases:
            abstract_methods.update(getattr(base, '__abstractmethods__', set()))

        # Add new abstract methods
        for key, value in namespace.items():
            if getattr(value, '__isabstractmethod__', False):
                abstract_methods.add(key)

        # Remove implemented methods
        implemented = {k for k, v in namespace.items() if callable(v) and not k.startswith('_')}
        abstract_methods -= implemented

        cls.__abstractmethods__ = frozenset(abstract_methods)

        if abstract_methods and name != 'AbstractBase':
            raise TypeError(f"Can't instantiate abstract class {name} with abstract methods: {abstract_methods}")

        return cls


def abstractmethod(func):
    func.__isabstractmethod__ = True
    return func


class AbstractBase(metaclass=StrictABCMeta):
    @abstractmethod
    def required_method(self):
        pass

    @abstractmethod
    def another_method(self):
        pass


class ConcreteImplementation(AbstractBase):
    def required_method(self):
        return "Implemented"

    def another_method(self):
        return "Also implemented"


# Dynamic Class Creation
def create_class_dynamically(name: str, bases: tuple, attributes: dict) -> Type:
    """Create a class dynamically using type()."""
    return type(name, bases, attributes)


# Metaclass for Deprecation Warnings
class DeprecationMeta(type):
    """Metaclass that warns about deprecated methods."""

    def __new__(mcs, name, bases, namespace):
        for key, value in namespace.items():
            if callable(value) and hasattr(value, '_deprecated'):
                @functools.wraps(value)
                def wrapper(self, *args, _func=value, **kwargs):
                    import warnings
                    warnings.warn(
                        f"{name}.{key} is deprecated",
                        DeprecationWarning,
                        stacklevel=2
                    )
                    return _func(self, *args, **kwargs)
                namespace[key] = wrapper
        return super().__new__(mcs, name, bases, namespace)


def deprecated(func):
    func._deprecated = True
    return func


class WithDeprecated(metaclass=DeprecationMeta):
    def new_method(self):
        return "New"

    @deprecated
    def old_method(self):
        return "Old"


# Metaclass for Multiple Inheritance Resolution
class OrderedMeta(type):
    """Metaclass that prints MRO information."""

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        print(f"MRO for {name}: {[c.__name__ for c in cls.__mro__]}")
        return cls


class BaseA(metaclass=OrderedMeta):
    pass


class BaseB(metaclass=OrderedMeta):
    pass


class DerivedFromBoth(BaseA, BaseB):
    pass


# Dynamic Class Modification
class MutableClass:
    """Class that can be modified at runtime."""

    def __init__(self):
        self.methods = {}

    def add_method(self, name: str, func: Callable):
        """Add a method dynamically."""
        setattr(self.__class__, name, func)
        self.methods[name] = func

    def remove_method(self, name: str):
        """Remove a method."""
        if hasattr(self.__class__, name):
            delattr(self.__class__, name)
            self.methods.pop(name, None)


def demo_basic_meta():
    print("--- Basic Metaclass ---")
    b = Base()
    d = Derived()
    print(f"Base created_by_meta: {b.created_by_meta}")
    print(f"Derived created_by_meta: {d.created_by_meta}")


def demo_singleton_meta():
    print("\n--- Singleton Metaclass ---")
    s1 = Singleton()
    s2 = Singleton()
    print(f"Same instance: {s1 is s2}")
    print(f"Value: {s1.value}")


def demo_registry_meta():
    print("\n--- Registry Metaclass ---")
    print(f"Registered plugins: {list(RegistryMeta.get_registry().keys())}")

    for name, plugin_class in RegistryMeta.get_registry().items():
        plugin = plugin_class()
        print(f"  {name}: {plugin.execute()}")


def demo_auto_property():
    print("\n--- Auto Property Metaclass ---")
    obj = AutoPropertyClass("Alice", 30, "alice@example.com")
    print(f"Name: {obj.name}")
    print(f"Age: {obj.age}")
    print(f"Email: {obj.email}")

    # Test type validation
    try:
        obj.age = "thirty"
    except TypeError as e:
        print(f"Type validation: {e}")


def demo_timing_meta():
    print("\n--- Timing Metaclass ---")
    obj = TimedClass()
    obj.slow_method()
    obj.fast_method()


def demo_strict_abc():
    print("\n--- Strict ABC Metaclass ---")
    try:
        # This would fail
        class BadImpl(AbstractBase):
            pass
        BadImpl()
    except TypeError as e:
        print(f"Caught expected error: {e}")

    impl = ConcreteImplementation()
    print(f"Required: {impl.required_method()}")
    print(f"Another: {impl.another_method()}")


def demo_deprecation_meta():
    print("\n--- Deprecation Metaclass ---")
    import warnings
    warnings.filterwarnings("always", category=DeprecationWarning)

    obj = WithDeprecated()
    print(obj.new_method())
    print(obj.old_method())  # Will show deprecation warning


def demo_dynamic_creation():
    print("\n--- Dynamic Class Creation ---")

    # Create class dynamically
    DynamicClass = create_class_dynamically(
        'DynamicClass',
        (),
        {'x': 10, 'y': 20, 'compute': lambda self: self.x + self.y}
    )

    obj = DynamicClass()
    print(f"Dynamic class compute: {obj.compute()}")

    # Modify class at runtime
    DynamicClass.z = 30
    print(f"Added z: {obj.z}")


def demo_mro():
    print("\n--- MRO Resolution ---")
    d = DerivedFromBoth()
    print(f"DerivedFromBoth MRO: {[c.__name__ for c in DerivedFromBoth.__mro__]}")


def demo_mutable_class():
    print("\n--- Mutable Class ---")
    obj = MutableClass()

    def greet(self):
        return f"Hello from {self.__class__.__name__}!"

    obj.add_method('greet', greet)
    print(obj.greet())

    obj.remove_method('greet')
    try:
        obj.greet()
    except AttributeError:
        print("Method removed successfully")


def demo_class_decorators_vs_metaclasses():
    print("\n--- Class Decorators vs Metaclasses ---")

    # Class decorator
    def add_repr(cls):
        cls.__repr__ = lambda self: f"{cls.__name__}({self.__dict__})"
        return cls

    @add_repr
    class DecoratedClass:
        def __init__(self, value):
            self.value = value

    # Metaclass
    class ReprMeta(type):
        def __new__(mcs, name, bases, namespace):
            cls = super().__new__(mcs, name, bases, namespace)
            cls.__repr__ = lambda self: f"{cls.__name__}({self.__dict__})"
            return cls

    class MetaClass(metaclass=ReprMeta):
        def __init__(self, value):
            self.value = value

    print(f"Decorated: {DecoratedClass(42)}")
    print(f"Metaclass: {MetaClass(42)}")


def main():
    print("=" * 60)
    print("METACLASS AND DYNAMIC CLASSES")
    print("=" * 60)

    demo_basic_meta()
    demo_singleton_meta()
    demo_registry_meta()
    demo_auto_property()
    demo_timing_meta()
    demo_strict_abc()
    demo_deprecation_meta()
    demo_dynamic_creation()
    demo_mro()
    demo_mutable_class()
    demo_class_decorators_vs_metaclasses()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try metaclass (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  create name base1 base2 - create class dynamically")
            print("  mro class - show MRO")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'create':
                name = cmd[1]
                bases = tuple(cmd[2:]) if len(cmd) > 2 else ()
                # Convert base names to actual classes
                base_classes = []
                for b in bases:
                    if b == 'object':
                        base_classes.append(object)
                    else:
                        # Try to find in globals
                        base_classes.append(globals().get(b, object))
                cls = type(name, tuple(base_classes), {})
                print(f"Created {name} with bases {[c.__name__ for c in cls.__bases__]}")
            elif cmd[0] == 'mro':
                cls_name = cmd[1]
                cls = globals().get(cls_name)
                if cls:
                    print(f"MRO: {[c.__name__ for c in cls.__mro__]}")
                else:
                    print(f"Class {cls_name} not found")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


import time
import functools
if __name__ == "__main__":
    main()