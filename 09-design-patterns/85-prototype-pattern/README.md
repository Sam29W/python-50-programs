# Program 85: Prototype Pattern

## Problem
Create new objects by copying an existing prototype instance.

## Approach
**Prototype**: Objects implement a `clone()` method. Prototypes are stored in a registry and cloned when needed.

**Variations**:
- Shallow vs deep copy
- Custom clone behavior
- Prototype registry/manager
- Serializable prototypes

## How to Run
```bash
python 09-design-patterns/85-prototype-pattern/main.py
```

## Sample Output
```
=== PROTOTYPE PATTERN ===

--- Basic Prototype ---
Original: Document('Original Report' by John Doe)
Clone 1: Document('Clone 1 (copy)' by John Doe)
Clone 2: Document('Shallow Clone' by John Doe)
Original metadata: {'department': 'Marketing'}
Clone2 metadata: {'department': 'Marketing'}
```

## Try It Yourself
1. Implement prototype with copy-on-write
2. Add prototype versioning
3. Create prototype with differential cloning
3. Implement prototype for database records