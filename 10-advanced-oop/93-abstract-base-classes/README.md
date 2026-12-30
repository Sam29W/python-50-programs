# Program 93: Abstract Base Classes

## Problem
Define interfaces that concrete classes must implement using Abstract Base Classes (ABC).

## Approach
**ABC**: Use `abc.ABC` and `@abstractmethod` to define contracts. Supports abstract methods, properties, classmethods, staticmethods.

## Features
- Abstract methods, properties, classmethods, staticmethods
- Virtual subclasses with `__init_subclass__`
- Protocol-based structural subtyping
- Generic ABCs with TypeVar
- Multiple inheritance with mixins
- Abstract context managers and iterators

## How to Run
```bash
python 10-advanced-oop/93-abstract-base-classes/main.py
```

## Sample Output
```
=== ABSTRACT BASE CLASSES ===

--- Basic ABC ---
Circle: area=78.54, perimeter=31.42
Rectangle: area=24.00, perimeter=20.00
```

## Try It Yourself
1. Implement ABC for plugin architecture
2. Add ABC for database drivers
3. Create ABC for serialization formats
4. Implement ABC for authentication backends