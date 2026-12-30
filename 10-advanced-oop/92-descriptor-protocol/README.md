# Program 92: Descriptor Protocol

## Problem
Implement the descriptor protocol to customize attribute access in Python classes.

## Approach
**Descriptor**: An object that defines __get__, __set__, and/or __delete__ methods. Controls attribute access behavior.

**Types of Descriptors**:
- Data descriptors (have __set__ or __delete__)
- Non-data descriptors (only __get__)
- Property, classmethod, staticmethod are built-in descriptors

## How to Run
```bash
python 10-advanced-oop/92-descriptor-protocol/main.py
```

## Sample Output
```
=== DESCRIPTOR PROTOCOL ===

--- Basic Descriptors ---
Name: Alice
Age: 30
Email: alice@example.com
Height (cm): 165
Height (inches): 64.96
```

## Try It Yourself
1. Implement descriptor for database field mapping
2. Add descriptor for unit conversion
3. Create descriptor for lazy loading
4. Implement descriptor for weak reference caching