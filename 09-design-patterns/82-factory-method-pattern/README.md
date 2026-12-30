# Program 82: Factory Method Pattern

## Problem
Define an interface for creating objects but let subclasses decide which class to instantiate.

## Approach
**Factory Method**: Creator class declares factory method returning Product. ConcreteCreators override to return ConcreteProducts.

**Variations**:
- Parameterized factory with registration
- Template method using factory method
- Dependency injection of creator

## How to Run
```bash
python 09-design-patterns/82-factory-method-pattern/main.py
```

## Sample Output
```
=== FACTORY METHOD PATTERN ===

--- Basic Factory Method ---
Opening Word document: report.docx
Saving Word document: report.docx
Closing Word document: report.docx
```

## Try It Yourself
1. Implement Abstract Factory (factory of factories)
2. Add prototype-based creation
3. Create factory with object pooling
4. Implement factory with plugin system