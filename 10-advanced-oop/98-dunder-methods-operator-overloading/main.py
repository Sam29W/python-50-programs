"""
Dunder Methods and Operator Overloading - Advanced Python

Dunder (double underscore) methods allow classes to define behavior for
built-in operations like arithmetic, comparison, indexing, and more.
"""

from typing: Any, List, Dict, Optional, Union, overload
from dataclasses import dataclass
import math
import copy


# Arithmetic Operators
class Vector:
    """2D vector with arithmetic operator overloading."""

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # Addition
    def __add__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x + other.x, self.y + other.y)

    def __radd__(self, other: 'Vector') -> 'Vector':
        return self.__add__(other)

    def __iadd__(self, other: 'Vector') -> 'Vector':
        self.x += other.x
        self.y += other.y
        return self

    # Subtraction
    def __sub__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x - other.x, self.y - other.y)

    def __rsub__(self, other: 'Vector') -> 'Vector':
        return Vector(other.x - self.x, other.y - self.y)

    def __isub__(self, other: 'Vector') -> 'Vector':
        self.x -= other.x
        self.y -= other.y
        return self

    # Multiplication (scalar)
    def __mul__(self, scalar: float) -> 'Vector':
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar: float) -> 'Vector':
        return self.__mul__(scalar)

    def __imul__(self, scalar: float) -> 'Vector':
        self.x *= scalar
        self.y *= scalar
        return self

    # Division (scalar)
    def __truediv__(self, scalar: float) -> 'Vector':
        return Vector(self.x / scalar, self.y / scalar)

    def __rtruediv__(self, scalar: float) -> 'Vector':
        return Vector(scalar / self.x, scalar / self.y)

    def __itruediv__(self, scalar: float) -> 'Vector':
        self.x /= scalar
        self.y /= scalar
        return self

    # Floor division
    def __floordiv__(self, scalar: float) -> 'Vector':
        return Vector(self.x // scalar, self.y // scalar)

    # Modulo
    def __mod__(self, scalar: float) -> 'Vector':
        return Vector(self.x % scalar, self.y % scalar)

    # Power
    def __pow__(self, power: float) -> 'Vector':
        return Vector(self.x ** power, self.y ** power)

    # Negation
    def __neg__(self) -> 'Vector':
        return Vector(-self.x, -self.y)

    # Positive
    def __pos__(self) -> 'Vector':
        return Vector(+self.x, +self.y)

    # Absolute value
    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)

    # Comparison
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __ne__(self, other: object) -> bool:
        return not self.__eq__(other)

    def __lt__(self, other: 'Vector') -> bool:
        return abs(self) < abs(other)

    def __le__(self, other: 'Vector') -> bool:
        return abs(self) <= abs(other)

    def __gt__(self, other: 'Vector') -> bool:
        return abs(self) > abs(other)

    def __ge__(self, other: 'Vector') -> bool:
        return abs(self) >= abs(other)

    # Hash
    def __hash__(self) -> int:
        return hash((self.x, self.y))

    # String representation
    def __str__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    # Boolean
    def __bool__(self) -> bool:
        return self.x != 0 or self.y != 0


# Complex Number Class
@dataclass
class Complex:
    """Complex number with full operator overloading."""

    real: float
    imag: float

    def __add__(self, other: Union['Complex', float]) -> 'Complex':
        if isinstance(other, Complex):
            return Complex(self.real + other.real, self.imag + other.imag)
        return Complex(self.real + other, self.imag)

    def __radd__(self, other: float) -> 'Complex':
        return self.__add__(other)

    def __sub__(self, other: Union['Complex', float]) -> 'Complex':
        if isinstance(other, Complex):
            return Complex(self.real - other.real, self.imag - other.imag)
        return Complex(self.real - other, self.imag)

    def __rsub__(self, other: float) -> 'Complex':
        return Complex(other - self.real, -self.imag)

    def __mul__(self, other: Union['Complex', float]) -> 'Complex':
        if isinstance(other, Complex):
            return Complex(
                self.real * other.real - self.imag * other.imag,
                self.real * other.imag + self.imag * other.real
            )
        return Complex(self.real * other, self.imag * other)

    def __rmul__(self, other: float) -> 'Complex':
        return self.__mul__(other)

    def __truediv__(self, other: Union['Complex', float]) -> 'Complex':
        if isinstance(other, Complex):
            denom = other.real**2 + other.imag**2
            return Complex(
                (self.real * other.real + self.imag * other.imag) / denom,
                (self.imag * other.real - self.real * other.imag) / denom
            )
        return Complex(self.real / other, self.imag / other)

    def __neg__(self) -> 'Complex':
        return Complex(-self.real, -self.imag)

    def __abs__(self) -> float:
        return math.hypot(self.real, self.imag)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Complex):
            return NotImplemented
        return self.real == other.real and self.imag == other.imag

    def __str__(self) -> str:
        if self.imag >= 0:
            return f"{self.real} + {self.imag}i"
        return f"{self.real} - {abs(self.imag)}i"


# Matrix Class
class Matrix:
    """Matrix with arithmetic operations."""

    def __init__(self, data: List[List[float]]):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0]) if data else 0

    def __add__(self, other: 'Matrix') -> 'Matrix':
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrix dimensions must match")
        result = [
            [self.data[i][j] + other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def __sub__(self, other: 'Matrix') -> 'Matrix':
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrix dimensions must match")
        result = [
            [self.data[i][j] - other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def __mul__(self, other: Union['Matrix', float]) -> 'Matrix':
        if isinstance(other, Matrix):
            if self.cols != other.rows:
                raise ValueError("Matrix dimensions incompatible")
            result = [
                [
                    sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
                    for j in range(other.cols)
                ]
                for i in range(self.rows)
            ]
            return Matrix(result)
        else:  # scalar multiplication
            result = [
                [self.data[i][j] * other for j in range(self.cols)]
                for i in range(self.rows)
            ]
            return Matrix(result)

    def __rmul__(self, scalar: float) -> 'Matrix':
        return self.__mul__(scalar)

    def __matmul__(self, other: 'Matrix') -> 'Matrix':
        """Matrix multiplication using @ operator."""
        return self.__mul__(other)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Matrix):
            return NotImplemented
        return self.data == other.data

    def __str__(self) -> str:
        return '\n'.join([' '.join(map(str, row)) for row in self.data])

    def transpose(self) -> 'Matrix':
        result = [[self.data[j][i] for j in range(self.rows)] for i in range(self.cols)]
        return Matrix(result)


# Custom Container with Indexing
class CustomList:
    """Custom list with custom indexing."""

    def __init__(self, *items):
        self._data = list(items)

    # Indexing
    def __getitem__(self, index: Union[int, slice]) -> Any:
        if isinstance(index, slice):
            return CustomList(*self._data[index])
        return self._data[index]

    def __setitem__(self, index: Union[int, slice], value: Any):
        self._data[index] = value

    def __delitem__(self, index: Union[int, slice]):
        del self._data[index]

    # Length
    def __len__(self) -> int:
        return len(self._data)

    # Iteration
    def __iter__(self):
        return iter(self._data)

    def __reversed__(self):
        return reversed(self._data)

    # Contains
    def __contains__(self, item: Any) -> bool:
        return item in self._data

    # Concatenation
    def __add__(self, other: 'CustomList') -> 'CustomList':
        return CustomList(*(self._data + other._data))

    def __iadd__(self, other: 'CustomList') -> 'CustomList':
        self._data.extend(other._data)
        return self

    def __mul__(self, n: int) -> 'CustomList':
        return CustomList(*(self._data * n))

    def __rmul__(self, n: int) -> 'CustomList':
        return self.__mul__(n)

    def __str__(self) -> str:
        return str(self._data)

    def __repr__(self) -> str:
        return f"CustomList({self._data})"


# Callable Objects
class Multiplier:
    """Callable object that multiplies by a factor."""

    def __init__(self, factor: float):
        self.factor = factor
        self.call_count = 0

    def __call__(self, value: float) -> float:
        self.call_count += 1
        return value * self.factor

    def __str__(self) -> str:
        return f"Multiplier(factor={self.factor}, calls={self.call_count})"


class FunctionComposer:
    """Compose multiple functions."""

    def __init__(self, *functions):
        self.functions = functions

    def __call__(self, value: Any) -> Any:
        result = value
        for func in self.functions:
            result = func(result)
        return result


# Context Manager Objects
class Resource:
    """Object that acts as context manager."""

    def __init__(self, name: str):
        self.name = name
        self.active = False

    def __enter__(self):
        self.active = True
        print(f"Activating {self.name}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.active = False
        print(f"Deactivating {self.name}")
        return False


# Attribute Access Customization
class DynamicAttributes:
    """Object with dynamic attribute access."""

    def __init__(self):
        self._data = {}

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{name}'")

    def __setattr__(self, name: str, value: Any):
        if name.startswith('_'):
            super().__setattr__(name, value)
        else:
            if not hasattr(self, '_data'):
                super().__setattr__('_data', {})
            self._data[name] = value

    def __delattr__(self, name: str):
        if name in self._data:
            del self._data[name]
        else:
            super().__delattr__(name)

    def __dir__(self) -> List[str]:
        return list(self._data.keys()) + dir(type(self))


# Property-like Descriptor via Dunder Methods
class LazyProperty:
    """Property that computes on first access."""

    def __init__(self, func):
        self.func = func
        self.name = func.__name__

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        value = self.func(obj)
        setattr(obj, self.name, value)
        return value


class ExpensiveComputation:
    def __init__(self, data: List[int]):
        self.data = data

    @LazyProperty
    def sorted_data(self) -> List[int]:
        print("Sorting...")
        return sorted(self.data)

    @LazyProperty
    def statistics(self) -> Dict:
        print("Computing stats...")
        return {
            'sum': sum(self.data),
            'mean': sum(self.data) / len(self.data),
            'min': min(self.data),
            'max': max(self.data)
        }


# Overloading Comparison with total_ordering
from functools import total_ordering

@total_ordering
class Version:
    def __init__(self, version_str: str):
        self.parts = tuple(map(int, version_str.split('.')))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts == other.parts

    def __lt__(self, other: 'Version') -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts < other.parts

    def __str__(self) -> str:
        return '.'.join(map(str, self.parts))


# Custom Numeric Type
class Rational:
    """Rational number (fraction)."""

    def __init__(self, numerator: int, denominator: int = 1):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero")
        # Normalize
        gcd = math.gcd(numerator, denominator)
        self.numerator = numerator // gcd
        self.denominator = denominator // gcd
        if self.denominator < 0:
            self.numerator = -self.numerator
            self.denominator = -self.denominator

    def __add__(self, other: 'Rational') -> 'Rational':
        num = self.numerator * other.denominator + other.numerator * self.denominator
        den = self.denominator * other.denominator
        return Rational(num, den)

    def __sub__(self, other: 'Rational') -> 'Rational':
        num = self.numerator * other.denominator - other.numerator * self.denominator
        den = self.denominator * other.denominator
        return Rational(num, den)

    def __mul__(self, other: 'Rational') -> 'Rational':
        return Rational(self.numerator * other.numerator, self.denominator * other.denominator)

    def __truediv__(self, other: 'Rational') -> 'Rational':
        return Rational(self.numerator * other.denominator, self.denominator * other.numerator)

    def __neg__(self) -> 'Rational':
        return Rational(-self.numerator, self.denominator)

    def __abs__(self) -> 'Rational':
        return Rational(abs(self.numerator), self.denominator)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Rational):
            return NotImplemented
        return self.numerator == other.numerator and self.denominator == other.denominator

    def __lt__(self, other: 'Rational') -> bool:
        return self.numerator * other.denominator < other.numerator * self.denominator

    def __float__(self) -> float:
        return self.numerator / self.denominator

    def __int__(self) -> int:
        return self.numerator // self.denominator

    def __str__(self) -> str:
        if self.denominator == 1:
            return str(self.numerator)
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self) -> str:
        return f"Rational({self.numerator}, {self.denominator})"


# Custom Hash and Equality
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Person):
            return NotImplemented
        return self.name == other.name and self.age == other.age

    def __hash__(self) -> int:
        return hash((self.name, self.age))

    def __str__(self) -> str:
        return f"Person({self.name}, {self.age})"


# Copy Protocol
class Cloneable:
    def __init__(self, value: Any):
        self.value = value
        self.metadata = {}

    def __copy__(self):
        new = Cloneable(self.value)
        new.metadata = self.metadata.copy()
        return new

    def __deepcopy__(self, memo):
        new = Cloneable(copy.deepcopy(self.value, memo))
        new.metadata = copy.deepcopy(self.metadata, memo)
        return new


def demo_vector():
    print("--- Vector Operations ---")

    v1 = Vector(3, 4)
    v2 = Vector(1, 2)

    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    print(f"v1 + v2 = {v1 + v2}")
    print(f"v1 - v2 = {v1 - v2}")
    print(f"v1 * 3 = {v1 * 3}")
    print(f"3 * v1 = {3 * v1}")
    print(f"v1 / 2 = {v1 / 2}")
    print(f"-v1 = {-v1}")
    print(f"abs(v1) = {abs(v1)}")
    print(f"v1 == v2: {v1 == v2}")
    print(f"v1 < v2: {v1 < v2}")

    # In-place
    v3 = Vector(1, 1)
    v3 += Vector(2, 2)
    print(f"In-place add: {v3}")


def demo_complex():
    print("\n--- Complex Numbers ---")

    c1 = Complex(3, 4)
    c2 = Complex(1, 2)

    print(f"c1 = {c1}")
    print(f"c2 = {c2}")
    print(f"c1 + c2 = {c1 + c2}")
    print(f"c1 - c2 = {c1 - c2}")
    print(f"c1 * c2 = {c1 * c2}")
    print(f"c1 / c2 = {c1 / c2}")
    print(f"abs(c1) = {abs(c1)}")


def demo_matrix():
    print("\n--- Matrix Operations ---")

    m1 = Matrix([[1, 2], [3, 4]])
    m2 = Matrix([[5, 6], [7, 8]])

    print(f"m1:\n{m1}")
    print(f"m2:\n{m2}")
    print(f"m1 + m2:\n{m1 + m2}")
    print(f"m1 - m2:\n{m1 - m2}")
    print(f"m1 * m2:\n{m1 * m2}")
    print(f"m1 @ m2:\n{m1 @ m2}")
    print(f"m1 * 2:\n{m1 * 2}")
    print(f"m1.T:\n{m1.transpose()}")


def demo_custom_list():
    print("\n--- Custom List ---")

    cl = CustomList(1, 2, 3, 4, 5)
    print(f"cl = {cl}")
    print(f"cl[1] = {cl[1]}")
    print(f"cl[1:3] = {cl[1:3]}")
    print(f"len(cl) = {len(cl)}")
    print(f"3 in cl = {3 in cl}")
    print(f"reversed: {list(reversed(cl))}")

    cl2 = CustomList(6, 7)
    cl += cl2
    print(f"cl + cl2 = {cl}")

    cl3 = cl * 2
    print(f"cl * 2 = {cl3}")


def demo_callable():
    print("\n--- Callable Objects ---")

    mult = Multiplier(5)
    print(f"mult(10) = {mult(10)}")
    print(f"mult(3) = {mult(3)}")
    print(f"mult = {mult}")

    # Function composition
    compose = FunctionComposer(str, len)
    print(f"compose('hello') = {compose('hello')}")


def demo_context_manager_object():
    print("\n--- Context Manager Objects ---")

    with Resource("Database") as db:
        print("Inside context")


def demo_dynamic_attributes():
    print("\n--- Dynamic Attributes ---")

    obj = DynamicAttributes()
    obj.name = "Alice"
    obj.age = 30
    obj.city = "NYC"

    print(f"obj.name = {obj.name}")
    print(f"obj.age = {obj.age}")
    print(f"dir(obj) = {dir(obj)}")

    del obj.age
    try:
        print(obj.age)
    except AttributeError as e:
        print(f"Deleted: {e}")


def demo_lazy_property():
    print("\n--- Lazy Property ---")

    comp = ExpensiveComputation([5, 3, 8, 1, 9])

    print("First access to sorted_data:")
    print(f"  {comp.sorted_data}")

    print("Second access (cached):")
    print(f"  {comp.sorted_data}")

    print("\nFirst access to statistics:")
    print(f"  {comp.statistics}")

    print("Second access (cached):")
    print(f"  {comp.statistics}")


def demo_total_ordering():
    print("\n--- total_ordering ---")

    v1 = Version("1.0.0")
    v2 = Version("1.2.0")
    v3 = Version("1.1.5")

    versions = [v3, v1, v2]
    print(f"Sorted: {sorted(versions)}")


def demo_rational():
    print("\n--- Rational Numbers ---")

    r1 = Rational(1, 2)
    r2 = Rational(3, 4)

    print(f"r1 = {r1}")
    print(f"r2 = {r2}")
    print(f"r1 + r2 = {r1 + r2}")
    print(f"r1 - r2 = {r1 - r2}")
    print(f"r1 * r2 = {r1 * r2}")
    print(f"r1 / r2 = {r1 / r2}")
    print(f"float(r1) = {float(r1)}")
    print(f"int(r1) = {int(r1)}")


def demo_person_hash():
    print("\n--- Hash and Equality ---")

    p1 = Person("Alice", 30)
    p2 = Person("Alice", 30)
    p3 = Person("Bob", 25)

    print(f"p1 == p2: {p1 == p2}")
    print(f"hash(p1) == hash(p2): {hash(p1) == hash(p2)}")

    people = {p1: "first", p3: "second"}
    print(f"Dict with Person keys: {people}")


def demo_copy_protocol():
    print("\n--- Copy Protocol ---")

    original = Cloneable([1, 2, 3])
    original.metadata = {"source": "test"}

    shallow = copy.copy(original)
    deep = copy.deepcopy(original)

    original.value.append(4)
    original.metadata["modified"] = True

    print(f"Original: {original.value}, {original.metadata}")
    print(f"Shallow: {shallow.value}, {shallow.metadata}")
    print(f"Deep: {deep.value}, {deep.metadata}")


def main():
    print("=" * 60)
    print("DUNDER METHODS AND OPERATOR OVERLOADING")
    print("=" * 60)

    demo_vector()
    demo_complex()
    demo_matrix()
    demo_custom_list()
    demo_callable()
    demo_context_manager_object()
    demo_dynamic_attributes()
    demo_lazy_property()
    demo_total_ordering()
    demo_rational()
    demo_person_hash()
    demo_copy_protocol()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try dunder methods (or press Enter to skip):")
    try:
        v1 = Vector(3, 4)
        v2 = Vector(1, 2)

        while True:
            print("\nCommands:")
            print("  add - v1 + v2")
            print("  sub - v1 - v2")
            print("  mul n - v1 * n")
            print("  div n - v1 / n")
            print("  neg - -v1")
            print("  abs - abs(v1)")
            print("  cmp - v1 < v2")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'add':
                print(f"v1 + v2 = {v1 + v2}")
            elif cmd[0] == 'sub':
                print(f"v1 - v2 = {v1 - v2}")
            elif cmd[0] == 'mul':
                n = float(cmd[1]) if len(cmd) > 1 else 2
                print(f"v1 * {n} = {v1 * n}")
            elif cmd[0] == 'div':
                n = float(cmd[1]) if len(cmd) > 1 else 2
                print(f"v1 / {n} = {v1 / n}")
            elif cmd[0] == 'neg':
                print(f"-v1 = {-v1}")
            elif cmd[0] == 'abs':
                print(f"abs(v1) = {abs(v1)}")
            elif cmd[0] == 'cmp':
                print(f"v1 < v2: {v1 < v2}")
                print(f"v1 == v2: {v1 == v2}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()