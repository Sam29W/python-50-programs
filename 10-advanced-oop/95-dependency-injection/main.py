"""
Dependency Injection - Inversion of Control

Dependency Injection (DI) is a design pattern where dependencies are provided
to a class rather than created by the class itself. This promotes loose coupling
and testability.
"""

from abc import ABC, abstractmethod
from typing: Any, Dict, List, Optional, Callable, Type, TypeVar, Generic
from dataclasses import dataclass, field
import inspect
import threading


# Service Interfaces
class Database(ABC):
    @abstractmethod
    def connect(self) -> bool:
        pass

    @abstractmethod
    def query(self, sql: str) -> List[Dict]:
        pass

    @abstractmethod
    def close(self) -> None:
        pass


class Cache(ABC):
    @abstractmethod
    def get(self, key: str) -> Optional[str]:
        pass

    @abstractmethod
    def set(self, key: str, value: str, ttl: int = 3600) -> None:
        pass

    @abstractmethod
    def delete(self, key: str) -> None:
        pass


class Logger(ABC):
    @abstractmethod
    def log(self, level: str, message: str) -> None:
        pass


# Concrete Implementations
class PostgreSQLDatabase(Database):
    def __init__(self, host: str = "localhost", port: int = 5432):
        self.host = host
        self.port = port
        self.connected = False

    def connect(self) -> bool:
        self.connected = True
        print(f"Connected to PostgreSQL at {self.host}:{self.port}")
        return True

    def query(self, sql: str) -> List[Dict]:
        if not self.connected:
            raise RuntimeError("Not connected")
        print(f"Executing: {sql}")
        return [{"id": 1, "data": "sample"}]

    def close(self) -> None:
        self.connected = False
        print("PostgreSQL connection closed")


class MySQLDatabase(Database):
    def __init__(self, host: str = "localhost", port: int = 3306):
        self.host = host
        self.port = port
        self.connected = False

    def connect(self) -> bool:
        self.connected = True
        print(f"Connected to MySQL at {self.host}:{self.port}")
        return True

    def query(self, sql: str) -> List[Dict]:
        if not self.connected:
            raise RuntimeError("Not connected")
        print(f"Executing: {sql}")
        return [{"id": 1, "data": "mysql"}]

    def close(self) -> None:
        self.connected = False
        print("MySQL connection closed")


class RedisCache(Cache):
    def __init__(self, host: str = "localhost", port: int = 6379):
        self.host = host
        self.port = port
        self._data: Dict[str, str] = {}

    def get(self, key: str) -> Optional[str]:
        return self._data.get(key)

    def set(self, key: str, value: str, ttl: int = 3600) -> None:
        self._data[key] = value
        print(f"Redis: SET {key} = {value}")

    def delete(self, key: str) -> None:
        self._data.pop(key, None)
        print(f"Redis: DEL {key}")


class InMemoryCache(Cache):
    def __init__(self):
        self._data: Dict[str, str] = {}

    def get(self, key: str) -> Optional[str]:
        return self._data.get(key)

    def set(self, key: str, value: str, ttl: int = 3600) -> None:
        self._data[key] = value
        print(f"Memory: SET {key} = {value}")

    def delete(self, key: str) -> None:
        self._data.pop(key, None)
        print(f"Memory: DEL {key}")


class ConsoleLogger(Logger):
    def log(self, level: str, message: str) -> None:
        print(f"[{level}] {message}")


class FileLogger(Logger):
    def __init__(self, filepath: str):
        self.filepath = filepath

    def log(self, level: str, message: str) -> None:
        with open(self.filepath, "a") as f:
            f.write(f"[{level}] {message}\n")
        print(f"[{level}] {message} (written to {self.filepath})")


# Service Classes
class UserService:
    def __init__(self, database: Database, cache: Cache, logger: Logger):
        self.database = database
        self.cache = cache
        self.logger = logger

    def get_user(self, user_id: int) -> Optional[Dict]:
        # Try cache first
        cached = self.cache.get(f"user:{user_id}")
        if cached:
            self.logger.log("DEBUG", f"Cache hit for user {user_id}")
            return {"id": user_id, "name": cached}

        # Query database
        self.logger.log("INFO", f"Querying database for user {user_id}")
        self.database.connect()
        results = self.database.query(f"SELECT * FROM users WHERE id = {user_id}")
        self.database.close()

        if results:
            user = results[0]
            self.cache.set(f"user:{user_id}", user["name"])
            return user
        return None

    def create_user(self, name: str) -> Dict:
        self.logger.log("INFO", f"Creating user: {name}")
        # In real implementation, would insert into database
        user = {"id": 1, "name": name}
        self.cache.set(f"user:{user['id']}", name)
        return user


class OrderService:
    def __init__(self, database: Database, logger: Logger):
        self.database = database
        self.logger = logger

    def create_order(self, user_id: int, items: List[Dict]) -> Dict:
        self.logger.log("INFO", f"Creating order for user {user_id}")
        self.database.connect()
        # In real implementation, would insert order
        order = {"id": 1, "user_id": user_id, "items": items, "total": 100.0}
        self.database.close()
        return order


# Manual Dependency Injection
def manual_di():
    print("--- Manual Dependency Injection ---")

    # Create dependencies
    db = PostgreSQLDatabase()
    cache = RedisCache()
    logger = ConsoleLogger()

    # Inject into services
    user_service = UserService(db, cache, logger)
    order_service = OrderService(db, logger)

    # Use services
    user = user_service.get_user(1)
    print(f"User: {user}")

    order = order_service.create_order(1, [{"product": "Widget", "qty": 2}])
    print(f"Order: {order}")


# Simple DI Container
class DIContainer:
    """Simple dependency injection container."""

    def __init__(self):
        self._services: Dict[Type, Any] = {}
        self._factories: Dict[Type, Callable] = {}
        self._singletons: Dict[Type, bool] = {}
        self._lock = threading.Lock()

    def register(self, interface: Type, implementation: Type = None,
                 factory: Callable = None, singleton: bool = True):
        """Register a service implementation or factory."""
        with self._lock:
            if implementation:
                self._services[interface] = implementation
            elif factory:
                self._factories[interface] = factory
            else:
                raise ValueError("Must provide implementation or factory")
            self._singletons[interface] = singleton

    def register_instance(self, interface: Type, instance: Any):
        """Register a pre-created instance."""
        with self._lock:
            self._services[interface] = instance
            self._singletons[interface] = True

    def resolve(self, interface: Type) -> Any:
        """Resolve a service instance."""
        with self._lock:
            # Check if already instantiated singleton
            if interface in self._services and not isinstance(self._services[interface], type):
                return self._services[interface]

            # Check factory
            if interface in self._factories:
                instance = self._factories[interface]()
                if self._singletons.get(interface, True):
                    self._services[interface] = instance
                return instance

            # Check registered class
            if interface in self._services:
                impl = self._services[interface]
                if isinstance(impl, type):
                    instance = impl()
                    if self._singletons.get(interface, True):
                        self._services[interface] = instance
                    return instance
                return impl

            raise ValueError(f"No registration for {interface}")

    def auto_wire(self, cls: Type) -> Any:
        """Automatically inject dependencies based on constructor signature."""
        sig = inspect.signature(cls.__init__)
        kwargs = {}
        for param_name, param in sig.parameters.items():
            if param_name == 'self':
                continue
            if param.annotation != inspect.Parameter.empty:
                try:
                    kwargs[param_name] = self.resolve(param.annotation)
                except ValueError:
                    if param.default == inspect.Parameter.empty:
                        raise
        return cls(**kwargs)


# Advanced DI Container with Scopes
class ScopedContainer:
    """DI Container with request/transient/singleton scopes."""

    class Scope:
        SINGLETON = "singleton"
        TRANSIENT = "transient"
        SCOPED = "scoped"

    def __init__(self):
        self._registrations: Dict[Type, Dict] = {}
        self._singletons: Dict[Type, Any] = {}
        self._scoped_instances: Dict[Type, Any] = {}
        self._lock = threading.Lock()

    def register(self, interface: Type, implementation: Type = None,
                 factory: Callable = None, scope: str = Scope.SINGLETON):
        with self._lock:
            self._registrations[interface] = {
                'implementation': implementation,
                'factory': factory,
                'scope': scope
            }

    def resolve(self, interface: Type) -> Any:
        with self._lock:
            if interface not in self._registrations:
                raise ValueError(f"No registration for {interface}")

            reg = self._registrations[interface]

            if reg['scope'] == self.Scope.SINGLETON:
                if interface not in self._singletons:
                    self._singletons[interface] = self._create_instance(reg)
                return self._singletons[interface]

            elif reg['scope'] == self.Scope.SCOPED:
                if interface not in self._scoped_instances:
                    self._scoped_instances[interface] = self._create_instance(reg)
                return self._scoped_instances[interface]

            else:  # TRANSIENT
                return self._create_instance(reg)

    def _create_instance(self, reg: Dict) -> Any:
        if reg['factory']:
            return reg['factory']()
        elif reg['implementation']:
            return reg['implementation']()
        raise ValueError("No implementation or factory")

    def clear_scoped(self):
        with self._lock:
            self._scoped_instances.clear()

    def create_scope(self) -> 'ScopedContainer':
        """Create a child container with shared singletons."""
        child = ScopedContainer()
        child._registrations = self._registrations.copy()
        child._singletons = self._singletons  # Share singletons
        return child


# Property Injection
class PropertyInjection:
    """Demonstrates property/setter injection."""

    def __init__(self):
        self._database: Optional[Database] = None
        self._cache: Optional[Cache] = None

    @property
    def database(self) -> Database:
        if self._database is None:
            raise ValueError("Database not injected")
        return self._database

    @database.setter
    def database(self, db: Database):
        self._database = db

    @property
    def cache(self) -> Cache:
        if self._cache is None:
            raise ValueError("Cache not injected")
        return self._cache

    @cache.setter
    def cache(self, c: Cache):
        self._cache = c

    def do_work(self):
        return f"Using {type(self.database).__name__} and {type(self.cache).__name__}"


# Method Injection
class MethodInjection:
    """Demonstrates method injection."""

    def process_with_db(self, database: Database):
        return f"Processing with {type(database).__name__}"

    def process_with_cache(self, cache: Cache):
        return f"Processing with {type(cache).__name__}"


# Interface-based Registration
class PaymentProcessor(ABC):
    @abstractmethod
    def charge(self, amount: float, currency: str) -> Dict:
        pass


class StripeProcessor(PaymentProcessor):
    def charge(self, amount: float, currency: str) -> Dict:
        return {"processor": "Stripe", "amount": amount, "currency": currency, "status": "success"}


class PayPalProcessor(PaymentProcessor):
    def charge(self, amount: float, currency: str) -> Dict:
        return {"processor": "PayPal", "amount": amount, "currency": currency, "status": "completed"}


class PaymentService:
    def __init__(self, processor: PaymentProcessor):
        self.processor = processor

    def process_payment(self, amount: float, currency: str) -> Dict:
        return self.processor.charge(amount, currency)


# Configuration-driven DI
class Config:
    def __init__(self, config_dict: Dict):
        self._config = config_dict

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)


def configure_container(config: Config) -> DIContainer:
    """Configure container from configuration."""
    container = DIContainer()

    # Database
    db_type = config.get("database.type", "postgresql")
    if db_type == "postgresql":
        container.register(Database, PostgreSQLDatabase)
    elif db_type == "mysql":
        container.register(Database, MySQLDatabase)

    # Cache
    cache_type = config.get("cache.type", "redis")
    if cache_type == "redis":
        container.register(Cache, RedisCache)
    elif cache_type == "memory":
        container.register(Cache, InMemoryCache)

    # Logger
    logger_type = config.get("logger.type", "console")
    if logger_type == "console":
        container.register(Logger, ConsoleLogger)
    elif logger_type == "file":
        filepath = config.get("logger.filepath", "app.log")
        container.register(Logger, lambda: FileLogger(filepath))

    return container


def demo_container():
    print("--- DI Container ---")

    container = DIContainer()

    # Register services
    container.register(Database, PostgreSQLDatabase)
    container.register(Cache, RedisCache)
    container.register(Logger, ConsoleLogger)

    # Resolve services
    db = container.resolve(Database)
    cache = container.resolve(Cache)
    logger = container.resolve(Logger)

    print(f"DB: {type(db).__name__}")
    print(f"Cache: {type(cache).__name__}")
    print(f"Logger: {type(logger).__name__}")

    # Auto-wire service
    user_service = container.auto_wire(UserService)
    print(f"UserService created with: {type(user_service.database).__name__}, {type(user_service.cache).__name__}")


def demo_scoped_container():
    print("\n--- Scoped Container ---")

    container = ScopedContainer()

    container.register(Database, PostgreSQLDatabase, scope=ScopedContainer.Scope.SINGLETON)
    container.register(Cache, RedisCache, scope=ScopedContainer.Scope.SCOPED)
    container.register(Logger, ConsoleLogger, scope=ScopedContainer.Scope.TRANSIENT)

    # Resolve in different scopes
    db1 = container.resolve(Database)
    db2 = container.resolve(Database)
    print(f"Singleton DB same: {db1 is db2}")

    cache1 = container.resolve(Cache)
    cache2 = container.resolve(Cache)
    print(f"Scoped Cache same: {cache1 is cache2}")

    logger1 = container.resolve(Logger)
    logger2 = container.resolve(Logger)
    print(f"Transient Logger same: {logger1 is logger2}")

    # Clear scoped and test again
    container.clear_scoped()
    cache3 = container.resolve(Cache)
    print(f"After clear, new scoped: {cache3 is cache1}")


def demo_property_injection():
    print("\n--- Property Injection ---")

    service = PropertyInjection()
    service.database = PostgreSQLDatabase()
    service.cache = InMemoryCache()

    print(service.do_work())


def demo_method_injection():
    print("\n--- Method Injection ---")

    service = MethodInjection()
    print(service.process_with_db(PostgreSQLDatabase()))
    print(service.process_with_cache(InMemoryCache()))


def demo_payment_processors():
    print("\n--- Payment Processors ---")

    container = DIContainer()
    container.register(PaymentProcessor, StripeProcessor)

    payment_service = container.auto_wire(PaymentService)
    result = payment_service.process_payment(99.99, "USD")
    print(f"Payment: {result}")

    # Switch to PayPal
    container.register(PaymentProcessor, PayPalProcessor)
    payment_service2 = container.auto_wire(PaymentService)
    result2 = payment_service2.process_payment(49.99, "EUR")
    print(f"Payment: {result2}")


def demo_config_driven():
    print("\n--- Configuration Driven DI ---")

    config = Config({
        "database.type": "mysql",
        "cache.type": "memory",
        "logger.type": "console"
    })

    container = configure_container(config)

    db = container.resolve(Database)
    cache = container.resolve(Cache)
    logger = container.resolve(Logger)

    print(f"DB: {type(db).__name__}")
    print(f"Cache: {type(cache).__name__}")
    print(f"Logger: {type(logger).__name__}")


def demo_factory_injection():
    print("\n--- Factory Injection ---")

    container = DIContainer()

    # Register factory for creating user services with different configs
    def create_user_service() -> UserService:
        return UserService(
            PostgreSQLDatabase(),
            RedisCache(),
            ConsoleLogger()
        )

    container.register(UserService, factory=create_user_service, singleton=False)

    service1 = container.resolve(UserService)
    service2 = container.resolve(UserService)
    print(f"Different instances: {service1 is not service2}")


def main():
    print("=" * 60)
    print("DEPENDENCY INJECTION")
    print("=" * 60)

    manual_di()
    demo_container()
    demo_scoped_container()
    demo_property_injection()
    demo_method_injection()
    demo_payment_processors()
    demo_config_driven()
    demo_factory_injection()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try DI (or press Enter to skip):")
    try:
        container = DIContainer()
        container.register(Database, PostgreSQLDatabase)
        container.register(Cache, InMemoryCache)
        container.register(Logger, ConsoleLogger)

        while True:
            print("\nCommands:")
            print("  resolve type - resolve service")
            print("  register iface impl - register")
            print("  auto Class - auto-wire")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'resolve':
                iface = globals().get(cmd[1])
                if iface:
                    instance = container.resolve(iface)
                    print(f"Resolved: {type(instance).__name__}")
                else:
                    print(f"Unknown type: {cmd[1]}")
            elif cmd[0] == 'register':
                iface = globals().get(cmd[1])
                impl = globals().get(cmd[2])
                if iface and impl:
                    container.register(iface, impl)
                    print(f"Registered {cmd[1]} -> {cmd[2]}")
                else:
                    print("Unknown types")
            elif cmd[0] == 'auto':
                cls = globals().get(cmd[1])
                if cls:
                    instance = container.auto_wire(cls)
                    print(f"Auto-wired: {type(instance).__name__}")
                else:
                    print(f"Unknown class: {cmd[1]}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()