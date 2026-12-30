# Program 87: Decorator Pattern

## Problem
Attach additional responsibilities to an object dynamically.

## Approach
**Decorator**: Wraps a component and adds behavior. Supports chaining multiple decorators.

**Types**:
- Class-based decorators (OOP)
- Functional decorators (Python's @decorator syntax)
- Data processing pipeline decorators
- HTTP middleware decorators

## How to Run
```bash
python 09-design-patterns/87-decorator-pattern/main.py
```

## Sample Output
```
=== DECORATOR PATTERN ===

--- Basic Decorators ---
[12:34:56] >>> SIMPLECOMPONENT!
```

## Try It Yourself
1. Implement decorator with dependency injection
2. Add decorator for async functions
3. Create decorator with parameter validation
4. Implement decorator with conditional logic