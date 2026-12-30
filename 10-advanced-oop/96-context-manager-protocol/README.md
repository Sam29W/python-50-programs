# Program 96: Context Manager Protocol

## Problem
Implement context managers for precise resource management using the `with` statement.

## Approach
**Context Manager**: Implements `__enter__` and `__exit__` methods. Can be used with `with` statement or as decorator.

## Types Implemented
- Basic context managers (Timer, DB, Lock, TempDir)
- ContextDecorator for dual use
- Resource pools with nested contexts
- Nested transactions with savepoints
- Profiling and config contexts
- Async context managers
- ExitStack for multiple resources
- Output capture, rate limiting, feature flags, time travel

## How to Run
```bash
python 10-advanced-oop/96-context-manager-protocol/main.py
```

## Sample Output
```
=== CONTEXT MANAGER PROTOCOL ===

--- Basic Context Managers ---
[Timer:sleep_test] Elapsed: 0.100123s
  DB Row: {'id': 1, 'name': 'Alice'}
  DB Row: {'id': 2, 'name': 'Bob'}
```

## Try It Yourself
1. Implement context manager for database transactions
2. Add context manager for API rate limiting
3. Create context manager for distributed tracing
4. Implement context manager for feature flags