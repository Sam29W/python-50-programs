# Program 84: Builder Pattern

## Problem
Separate the construction of a complex object from its representation.

## Approach
**Builder**: Provides step-by-step construction with fluent interface.
**Director**: Controls the construction process for standard configurations.
**Validated Builder**: Ensures required fields are set.
**Spec Builder**: Produces multiple output formats.

## How to Run
```bash
python 09-design-patterns/84-builder-pattern/main.py
```

## Sample Output
```
=== BUILDER PATTERN ===

--- Basic Builder ---
Computer(cpu: Intel i7-13700K; ram: 32GB DDR5; storage: 1TB NVMe SSD; ...)

--- Director ---
Gaming PC:
Computer(cpu: Intel i9-13900K; ram: 32GB DDR5-6000; storage: 2TB NVMe SSD; ...)
```

## Try It Yourself
1. Implement builder with object pooling
2. Add builder for immutable objects
3. Create builder with serialization
4. Implement hierarchical builder