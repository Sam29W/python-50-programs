"""
Singleton Pattern - Ensure Single Instance

The Singleton pattern ensures a class has only one instance and provides
a global point of access to it.
"""

import threading
from typing: Optional, Any
from dataclasses import dataclass
import weakref


# 1. Classic Singleton with __new__
class SingletonClassic:
    """Classic singleton using __new__."""
    _instance: Optional['SingletonClassic'] = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if not self._initialized:
            self.data = {}
            self._initialized = True

    def set(self, key: str, value: Any) -> None:
        self.data[key] = value

    def get(self, key: str) -> Any:
        return self.data.get(key)


# 2. Singleton with Metaclass
class SingletonMeta(type):
    """Metaclass for singleton."""
    _instances: dict = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class SingletonMetaClass(metaclass=SingletonMeta):
    """Singleton using metaclass."""
    def __init__(self):
        self.data = {}

    def set(self, key: str, value: Any) -> None:
        self.data[key] = value

    def get(self, key: str) -> Any:
        return self.data.get(key)


# 3. Module-level Singleton (Pythonic)
# In Python, modules are singletons by nature
# Just create a module with your state


# 4. Decorator-based Singleton
def singleton(cls):
    """Decorator to make a class a singleton."""
    instances = {}
    lock = threading.Lock()

    def get_instance(*args, **kwargs):
        if cls not in instances:
            with lock:
                if cls not in instances:
                    instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance


@singleton
class SingletonDecorated:
    def __init__(self):
        self.data = {}

    def set(self, key: str, value: Any) -> None:
        self.data[key] = value

    def get(self, key: str) -> Any:
        return self.data.get(key)


# 5. Borg Pattern (Shared State)
class Borg:
    """Borg pattern - all instances share state."""
    _shared_state = {}

    def __init__(self):
        self.__dict__ = self._shared_state
        if not hasattr(self, 'initialized'):
            self.data = {}
            self.initialized = True

    def set(self, key: str, value: Any) -> None:
        self.data[key] = value

    def get(self, key: str) -> Any:
        return self.data.get(key)


# 6. Singleton with Weak References (for caching)
class SingletonWeakRef:
    """Singleton that allows garbage collection."""
    _instances = weakref.WeakValueDictionary()
    _lock = threading.Lock()

    def __new__(cls):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__new__(cls)
                    instance._initialized = False
                    cls._instances[cls] = instance
        return cls._instances[cls]

    def __init__(self):
        if not self._initialized:
            self.data = {}
            self._initialized = True


# 7. Thread-local Singleton
class ThreadLocalSingleton:
    """Singleton per thread."""
    _local = threading.local()

    def __new__(cls):
        if not hasattr(cls._local, 'instance'):
            cls._local.instance = super().__new__(cls)
            cls._local.instance.data = {}
        return cls._local.instance


# 8. Database Connection Pool Singleton
class DatabasePool:
    """Thread-safe database connection pool singleton."""

    _instance = None
    _lock = threading.Lock()

    def __new__(cls, max_connections: int = 10):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self, max_connections: int = 10):
        if self._initialized:
            return
        self.max_connections = max_connections
        self.pool = []
        self.in_use = set()
        self._initialized = True

    def get_connection(self):
        if self.pool:
            conn = self.pool.pop()
        else:
            conn = self._create_connection()
        self.in_use.add(id(conn))
        return conn

    def return_connection(self, conn):
        if id(conn) in self.in_use:
            self.in_use.remove(id(conn))
            if len(self.pool) < self.max_connections:
                self.pool.append(conn)
            else:
                conn.close()

    def _create_connection(self):
        # Simulate connection creation
        return f"Connection-{len(self.pool) + len(self.in_use) + 1}"

    def close_all(self):
        for conn in self.pool:
            conn.close()
        self.pool.clear()


# 9. Configuration Singleton
class Config:
    """Configuration singleton."""

    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._config = {}
        return cls._instance

    def load(self, config_dict: dict) -> None:
        self._config.update(config_dict)

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self._config[key] = value


# 10. Logger Singleton
class Logger:
    """Logger singleton with multiple handlers."""

    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._handlers = []
                    cls._instance._level = "INFO"
        return cls._instance

    def add_handler(self, handler):
        self._handlers.append(handler)

    def log(self, level: str, message: str) -> None:
        if self._should_log(level):
            for handler in self._handlers:
                handler(level, message)

    def _should_log(self, level: str) -> bool:
        levels = {"DEBUG": 0, "INFO": 1, "WARNING": 2, "ERROR": 3}
        return levels.get(level, 1) >= levels.get(self._level, 1)


def demo_classic():
    print("--- Classic Singleton ---")
    s1 = SingletonClassic()
    s2 = SingletonClassic()
    print(f"Same instance: {s1 is s2}")
    s1.set("key", "value")
    print(f"s2.get('key'): {s2.get('key')}")


def demo_metaclass():
    print("\n--- Metaclass Singleton ---")
    s1 = SingletonMetaClass()
    s2 = SingletonMetaClass()
    print(f"Same instance: {s1 is s2}")
    s1.set("meta", "data")
    print(f"s2.get('meta'): {s2.get('meta')}")


def demo_decorator():
    print("\n--- Decorator Singleton ---")
    s1 = SingletonDecorated()
    s2 = SingletonDecorated()
    print(f"Same instance: {s1 is s2}")


def demo_borg():
    print("\n--- Borg Pattern (Shared State) ---")
    b1 = Borg()
    b2 = Borg()
    print(f"Same instance: {b1 is b2}")
    print(f"Same state: {b1.__dict__ is b2.__dict__}")
    b1.set("borg", "shared")
    print(f"b2.get('borg'): {b2.get('borg')}")


def demo_weakref():
    print("\n--- WeakRef Singleton ---")
    s1 = SingletonWeakRef()
    s2 = SingletonWeakRef()
    print(f"Same instance: {s1 is s2}")


def demo_thread_local():
    print("\n--- Thread-Local Singleton ---")
    tls1 = ThreadLocalSingleton()
    tls1.set("thread", "main")

    def worker():
        tls = ThreadLocalSingleton()
        tls.set("thread", "worker")
        print(f"Worker thread local: {tls.get('thread')}")

    t = threading.Thread(target=worker)
    t.start()
    t.join()
    print(f"Main thread local: {tls1.get('thread')}")


def demo_database_pool():
    print("\n--- Database Connection Pool ---")
    pool = DatabasePool(max_connections=3)

    def worker(worker_id):
        conn = pool.get_connection()
        print(f"  Worker {worker_id} got: {conn}")
        time.sleep(0.01)
        pool.return_connection(conn)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


def demo_config():
    print("\n--- Config Singleton ---")
    config = Config()
    config.load({"debug": True, "port": 8080})
    print(f"Debug: {config.get('debug')}")
    print(f"Port: {config.get('port')}")


def demo_logger():
    print("\n--- Logger Singleton ---")
    logger = Logger()
    logger.add_handler(lambda level, msg: print(f"[{level}] {msg}"))
    logger.log("INFO", "Application started")
    logger.log("ERROR", "Something went wrong")


def main():
    print("=" * 60)
    print("SINGLETON PATTERN")
    print("=" * 60)

    demo_classic()
    demo_metaclass()
    demo_decorator()
    demo_borg()
    demo_weakref()
    demo_thread_local()
    demo_database_pool()
    demo_config()
    demo_logger()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try singleton (or press Enter to skip):")
    try:
        config = Config()
        while True:
            print("\nCommands:")
            print("  set key value")
            print("  get key")
            print("  show")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'set':
                config.set(cmd[1], cmd[2])
                print(f"Set {cmd[1]} = {cmd[2]}")
            elif cmd[0] == 'get':
                print(f"{cmd[1]} = {config.get(cmd[1])}")
            elif cmd[0] == 'show':
                print(config._config)
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


import time
if __name__ == "__main__":
    main()