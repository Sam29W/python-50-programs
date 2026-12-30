# Program 98: Dunder Methods and Operator Overloading

## Problem
Implement special methods to enable operator overloading and customize class behavior.

## Approach
**Dunder Methods**: Special methods with double underscores that Python calls for built-in operations.

## Categories
- **Arithmetic**: `__add__`, `__sub__`, `__mul__`, `__truediv__`, `__pow__`, etc.
- **Comparison**: `__eq__`, `__lt__`, `__le__`, `__gt__`, `__ge__`
- **Unary**: `__neg__`, `__pos__`, `__abs__`, `__invert__`
- **Container**: `__len__`, `__getitem__`, `__setitem__`, `__delitem__`, `__contains__`, `__iter__`, `__reversed__`
- **Boolean**: `__bool__`
- **String**: `__str__`, `__repr__`, `__format__`
- **Callable**: `__call__`
- **Context Manager**: `__enter__`, `__exit__`
- **Attribute Access**: `__getattr__`, `__setattr__`, `__delattr__`, `__dir__`
- **Copy**: `__copy__`, `__deepcopy__`
- **Hash/Equality**: `__hash__`, `__eq__`
- **Comparison Helpers**: `@total_ordering`
- **Descriptors**: `__get__`, `__set__`, `__delete__`

## How to Run
```bash
python 10-advanced-oop/98-dunder-methods-operator-overloading/main.py
```

## Sample Output
```
=== DUNDER METHODS AND OPERATOR OVERLOADING ===

--- Vector Operations ---
v1 = Vector(3, 4)
v2 = Vector(1, 2)
v1 + v2 = Vector(4, 6)
abs(v1) = 5.0
```

## Try It Yourself
1. Implement `__matmul__` for matrix multiplication
2. Add `__getstate__`/`__setstate__` for custom pickling
3. Implement `__missing__` for dict-like classes
4. Add `__await__` for async support