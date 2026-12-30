# Program 90: Command Pattern

## Problem
Encapsulate a request as an object to parameterize clients, queue requests, and support undo/redo.

## Approach
**Command**: Encapsulate request as object with execute/undo methods.
- Simple commands
- Macro commands (composite)
- Transactional commands
- Undo/Redo manager

## How to Run
```bash
python 09-design-patterns/90-command-pattern/main.py
```

## Sample Output
```
=== COMMAND PATTERN ===

--- Basic Commands ---
Living Room light ON
Ceiling fan speed: 3
Executed: FanSpeed(Ceiling=3)
```

## Try It Yourself
1. Implement command with serialization
2. Add command with async execution
3. Create command with progress reporting
4. Implement command with dependencies