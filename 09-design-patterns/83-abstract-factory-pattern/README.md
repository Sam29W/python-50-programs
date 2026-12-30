# Program 83: Abstract Factory Pattern

## Problem
Provide an interface for creating families of related objects without specifying concrete classes.

## Approach
**Abstract Factory**: Declares creation methods for each abstract product. Concrete factories implement these methods to produce concrete products from a specific family.

## Structure
- AbstractProduct (Button, Checkbox, TextField)
- ConcreteProduct (WindowsButton, MacButton, etc.)
- AbstractFactory (GUIFactory)
- ConcreteFactory (WindowsFactory, MacFactory)

## How to Run
```bash
python 09-design-patterns/83-abstract-factory-pattern/main.py
```

## Sample Output
```
=== ABSTRACT FACTORY PATTERN ===

--- GUI Abstract Factory ---

windows UI:
Rendering UI:
  [Windows Button]
  [☐] Windows Checkbox
  [Windows TextField: '']
Windows button clicked
Windows checkbox: checked
Windows textfield set to: Hello Abstract Factory
```

## Try It Yourself
1. Implement Abstract Factory with dependency injection
2. Add runtime factory switching
3. Create factory with prototype pattern
4. Implement factory with object pooling