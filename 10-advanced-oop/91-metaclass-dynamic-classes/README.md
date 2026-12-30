# Program 91: Metaclass and Dynamic Classes

## Problem
Implement metaclasses to control class creation and enable dynamic class modification.

## Approach
**Metaclass**: A class whose instances are classes. Controls class creation, validation, registration, and behavior.

**Types of Metaclasses**:
- Validation metaclass
- Singleton metaclass
- Registry metaclass
- Property generation metaclass
- Timing/Logging metaclass
- Strict ABC enforcement
- Deprecation warnings

## How to Run
```bash
python 10-advanced-oop/91-metaclass-dynamic-classes/main.py
```

## Sample Output
```
=== METACLASS AND DYNAMIC CLASSES ===

--- Basic Metaclass ---
Creating class: Base
Creating class: Derived
Base created_by_meta: True
Derived created_by_meta: True
```

## Try It Yourself
1. Implement metaclass for ORM field mapping
2. Add metaclass for API endpoint registration
3. Create metaclass for configuration validation
4. Implement metaclass for event sourcing