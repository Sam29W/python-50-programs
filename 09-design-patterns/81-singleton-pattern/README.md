# Program 81: Singleton Pattern

## Problem
Ensure a class has only one instance and provide global access to it.

## Implementations
1. **Classic**: `__new__` override with double-checked locking
2. **Metaclass**: `SingletonMeta` metaclass
3. **Decorator**: `@singleton` decorator
4. **Borg Pattern**: Shared state across instances
5. **WeakRef**: Allows garbage collection
6. **Thread-Local**: Per-thread singleton
7. **Module-Level**: Python modules are natural singletons

## Use Cases
- Configuration management
- Database connection pools
- Logger
- Cache

## How to Run
```bash
python 09-design-patterns/81-singleton-pattern/main.py
```

## Sample Output
```
=== SINGLETON PATTERN ===

--- Classic Singleton ---
Same instance: True
s2.get('key'): value

--- Database Connection Pool ---
  Worker 0 got: Connection-1
  Worker 1 got: Connection-2
```

## Try It Yourself
1. Implement singleton with dependency injection
2. Add lazy initialization with async support
3. Create singleton registry for multiple singletons
4. Implement singleton with serialization support