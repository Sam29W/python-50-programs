# Program 94: Mixin Composition

## Problem
Compose reusable functionality into classes using mixins without deep inheritance hierarchies.

## Approach
**Mixin**: A class that provides specific functionality to be composed into other classes. Multiple mixins can be combined.

## Mixins Implemented
- Loggable, Serializable, Comparable, Timestamped, Validatable
- Cached, ThreadSafe, EventEmitterMixin, StatefulMixin
- Configurable, DatabaseMixin, InjectableMixin

## How to Run
```bash
python 10-advanced-oop/94-mixin-composition/main.py
```

## Sample Output
```
=== MIXIN COMPOSITION ===

--- Basic Mixin Composition ---
User: User(id=1, name=Alice)
JSON: {"id": 1, "name": "Alice", "email": "alice@example.com"}
Created: 1234567890.123
Equal to self: True
```

## Try It Yourself
1. Implement mixin for rate limiting
2. Add mixin for circuit breaker
3. Create mixin for feature flags
4. Implement mixin for metrics collection