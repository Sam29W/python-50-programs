"""
Decorator Pattern - Dynamic Behavior Extension

The Decorator pattern attaches additional responsibilities to an object
dynamically. Decorators provide a flexible alternative to subclassing.
"""

from abc import ABC, abstractmethod
from typing: List, Callable, Any, Optional
from dataclasses import dataclass, field
import time
import functools


# Component Interface
class Component(ABC):
    @abstractmethod
    def operation(self) -> str:
        pass


# Concrete Component
class SimpleComponent(Component):
    def operation(self) -> str:
        return "SimpleComponent"


# Abstract Decorator
class Decorator(Component):
    """Base decorator class."""

    def __init__(self, component: Component):
        self._component = component

    @property
    def component(self) -> Component:
        return self._component

    def operation(self) -> str:
        return self._component.operation()


# Concrete Decorators
class UppercaseDecorator(Decorator):
    def operation(self) -> str:
        return self._component.operation().upper()


class TimestampDecorator(Decorator):
    def operation(self) -> str:
        return f"[{time.strftime('%H:%M:%S')}] {self._component.operation()}"


class PrefixDecorator(Decorator):
    def __init__(self, component: Component, prefix: str):
        super().__init__(component)
        self._prefix = prefix

    def operation(self) -> str:
        return f"{self._prefix}{self._component.operation()}"


class SuffixDecorator(Decorator):
    def __init__(self, component: Component, suffix: str):
        super().__init__(component)
        self._suffix = suffix

    def operation(self) -> str:
        return f"{self._component.operation()}{self._suffix}"


class LoggingDecorator(Decorator):
    def operation(self) -> str:
        print(f"LOG: Calling operation on {self._component.__class__.__name__}")
        result = self._component.operation()
        print(f"LOG: Operation returned: {result}")
        return result


class RetryDecorator(Decorator):
    def __init__(self, component: Component, max_retries: int = 3, delay: float = 0.1):
        super().__init__(component)
        self.max_retries = max_retries
        self.delay = delay

    def operation(self) -> str:
        last_error = None
        for attempt in range(self.max_retries):
            try:
                return self._component.operation()
            except Exception as e:
                last_error = e
                if attempt < self.max_retries - 1:
                    time.sleep(self.delay)
        raise last_error


# Functional Decorators (Python's native decorators)
def log_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned: {result}")
        return result
    return wrapper


def timer(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper


def cache(func: Callable) -> Callable:
    cached = {}

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = str(args) + str(sorted(kwargs.items()))
        if key in cached:
            print(f"Cache hit for {func.__name__}")
            return cached[key]
        result = func(*args, **kwargs)
        cached[key] = result
        return result
    return wrapper


def retry(max_attempts: int = 3, delay: float = 0.1):
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


# Decorator for Data Processing Pipeline
class DataProcessor(ABC):
    @abstractmethod
    def process(self, data: Any) -> Any:
        pass


class BaseProcessor(DataProcessor):
    def process(self, data: Any) -> Any:
        return data


class ValidationProcessor(DataProcessor):
    def __init__(self, processor: DataProcessor, validator: Callable[[Any], bool]):
        self._processor = processor
        self._validator = validator

    def process(self, data: Any) -> Any:
        if not self._validator(data):
            raise ValueError(f"Validation failed for: {data}")
        return self._processor.process(data)


class TransformationProcessor(DataProcessor):
    def __init__(self, processor: DataProcessor, transformer: Callable[[Any], Any]):
        self._processor = processor
        self._transformer = transformer

    def process(self, data: Any) -> Any:
        data = self._transformer(data)
        return self._processor.process(data)


class LoggingProcessor(DataProcessor):
    def __init__(self, processor: DataProcessor):
        self._processor = processor

    def process(self, data: Any) -> Any:
        print(f"Processing: {data}")
        result = self._processor.process(data)
        print(f"Result: {result}")
        return result


# Decorator for HTTP Request/Response
class HttpHandler(ABC):
    @abstractmethod
    def handle(self, request: Dict) -> Dict:
        pass


class BaseHttpHandler(HttpHandler):
    def handle(self, request: Dict) -> Dict:
        return {"status": 200, "body": "OK"}


class AuthDecorator(HttpHandler):
    def __init__(self, handler: HttpHandler, required_role: str = None):
        self._handler = handler
        self._required_role = required_role

    def handle(self, request: Dict) -> Dict:
        if "user" not in request:
            return {"status": 401, "error": "Unauthorized"}

        if self._required_role and request["user"].get("role") != self._required_role:
            return {"status": 403, "error": "Forbidden"}

        return self._handler.handle(request)


class LoggingHttpDecorator(HttpHandler):
    def __init__(self, handler: HttpHandler):
        self._handler = handler

    def handle(self, request: Dict) -> Dict:
        print(f"HTTP Request: {request.get('method', 'GET')} {request.get('path', '/')}")
        start = time.time()
        response = self._handler.handle(request)
        elapsed = time.time() - start
        print(f"HTTP Response: {response.get('status')} ({elapsed:.4f}s)")
        return response


class RateLimitDecorator(HttpHandler):
    def __init__(self, handler: HttpHandler, max_requests: int = 10):
        self._handler = handler
        self._requests = {}

    def handle(self, request: Dict) -> Dict:
        client_ip = request.get("ip", "unknown")
        current = self._requests.get(client_ip, 0)

        if current >= 10:
            return {"status": 429, "error": "Rate limit exceeded"}

        self._requests[client_ip] = current + 1
        return self._handler.handle(request)


# Practical Example: Text Formatting Pipeline
class TextFormatter(ABC):
    @abstractmethod
    def format(self, text: str) -> str:
        pass


class PlainFormatter(TextFormatter):
    def format(self, text: str) -> str:
        return text


class BoldFormatter(TextFormatter):
    def __init__(self, formatter: TextFormatter):
        self._formatter = formatter

    def format(self, text: str) -> str:
        return f"**{self._formatter.format(text)}**"


class ItalicFormatter(TextFormatter):
    def __init__(self, formatter: TextFormatter):
        self._formatter = formatter

    def format(self, text: str) -> str:
        return f"*{self._formatter.format(text)}*"


class UnderlineFormatter(TextFormatter):
    def __init__(self, formatter: TextFormatter):
        self._formatter = formatter

    def format(self, text: str) -> str:
        return f"__{self._formatter.format(text)}__"


class CodeFormatter(TextFormatter):
    def __init__(self, formatter: TextFormatter):
        self._formatter = formatter

    def format(self, text: str) -> str:
        return f"`{self._formatter.format(text)}`"


class LinkFormatter(TextFormatter):
    def __init__(self, formatter: TextFormatter, url: str):
        self._formatter = formatter
        self._url = url

    def format(self, text: str) -> str:
        return f"[{self._formatter.format(text)}]({self._url})"


def demo_basic_decorators():
    print("--- Basic Decorators ---")

    component = SimpleComponent()

    # Chain decorators
    decorated = UppercaseDecorator(
        TimestampDecorator(
            PrefixDecorator(
                SuffixDecorator(component, "!"), ">>> "
            )
        )
    )

    print(decorated.operation())

    # With logging
    logged = LoggingDecorator(SimpleComponent())
    logged.operation()


def demo_functional_decorators():
    print("\n--- Functional Decorators ---")

    @log_calls
    @timer
    def compute_factorial(n: int) -> int:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    print(f"5! = {compute_factorial(5)}")
    print(f"5! again (cached): {compute_factorial(5)}")

    @cache
    def fibonacci(n: int) -> int:
        if n <= 1:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)

    print(f"Fibonacci(10) = {fibonacci(10)}")


def demo_retry_decorator():
    print("\n--- Retry Decorator ---")

    attempt_count = 0

    @retry(max_attempts=3, delay=0.01)
    def flaky_operation():
        global attempt_count
        attempt_count += 1
        if attempt_count < 3:
            raise ConnectionError("Temporary failure")
        return "Success!"

    print(flaky_operation())


def demo_data_processing():
    print("\n--- Data Processing Pipeline ---")

    processor = BaseProcessor()

    # Add validation
    processor = ValidationProcessor(processor, lambda x: isinstance(x, int) and x > 0)

    # Add transformation
    processor = TransformationProcessor(processor, lambda x: x * 2)

    # Add logging
    processor = LoggingProcessor(processor)

    print("Processing 5:")
    print(f"Result: {processor.process(5)}")

    print("\nProcessing -3 (should fail):")
    try:
        processor.process(-3)
    except ValueError as e:
        print(f"Validation error: {e}")


def demo_http_decorators():
    print("\n--- HTTP Decorators ---")

    handler = BaseHttpHandler()

    # Chain decorators
    handler = AuthDecorator(handler, required_role="admin")
    handler = LoggingHttpDecorator(handler)
    handler = RateLimitDecorator(handler, max_requests=3)

    # Test requests
    requests = [
        {"method": "GET", "path": "/api/users", "user": {"role": "admin"}, "ip": "1.2.3.4"},
        {"method": "GET", "path": "/api/users", "user": {"role": "user"}, "ip": "1.2.3.4"},
        {"method": "POST", "path": "/api/data", "user": {"role": "admin"}, "ip": "1.2.3.4"},
        {"method": "GET", "path": "/api/data", "user": {"role": "admin"}, "ip": "1.2.3.4"},
    ] * 3  # Repeat to test rate limiting

    for req in requests[:8]:
        response = handler.handle(req)
        print(f"  {req['method']} {req['path']} -> {response.get('status')}")


def demo_text_formatting():
    print("\n--- Text Formatting ---")

    formatter = PlainFormatter()

    # Chain formatters
    formatter = BoldFormatter(ItalicFormatter(formatter))
    formatted = formatter.format("Hello World")
    print(f"Bold + Italic: {formatted}")

    # Different combinations
    formatter = PlainFormatter()
    formatter = CodeFormatter(LinkFormatter(formatter, "https://example.com"))
    formatted = formatter.format("Click here")
    print(f"Code + Link: {formatted}")

    # Multiple decorators
    formatter = UnderlineFormatter(BoldFormatter(PlainFormatter()))
    formatted = formatter.format("Important")
    print(f"Underline + Bold: {formatted}")


def demo_stackable_decorators():
    print("\n--- Stackable Decorators ---")

    # Decorator that can be applied multiple times
    class CounterDecorator(Decorator):
        def __init__(self, component: Component):
            super().__init__(component)
            self.count = 0

        def operation(self) -> str:
            self.count += 1
            return f"[{self.count}] {self._component.operation()}"

    component = SimpleComponent()

    # Apply counter multiple times
    decorated = CounterDecorator(CounterDecorator(CounterDecorator(component)))

    for i in range(5):
        print(decorated.operation())

    print(f"Outer count: {decorated.count}")
    print(f"Middle count: {decorated._component.count}")
    print(f"Inner count: {decorated._component._component.count}")


def main():
    print("=" * 60)
    print("DECORATOR PATTERN")
    print("=" * 60)

    demo_basic_decorators()
    demo_functional_decorators()
    demo_retry_decorator()
    demo_data_processing()
    demo_http_decorators()
    demo_text_formatting()
    demo_stackable_decorators()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try decorator (or press Enter to skip):")
    try:
        component = SimpleComponent()

        while True:
            print("\nCommands:")
            print("  upper - add uppercase")
            print("  time - add timestamp")
            print("  prefix text - add prefix")
            print("  suffix text - add suffix")
            print("  log - add logging")
            print("  run - execute")
            print("  reset - start over")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'upper':
                component = UppercaseDecorator(component)
                print("Added uppercase")
            elif cmd[0] == 'time':
                component = TimestampDecorator(component)
                print("Added timestamp")
            elif cmd[0] == 'prefix':
                prefix = ' '.join(cmd[1:])
                component = PrefixDecorator(component, prefix)
                print(f"Added prefix: {prefix}")
            elif cmd[0] == 'suffix':
                suffix = ' '.join(cmd[1:])
                component = SuffixDecorator(component, suffix)
                print(f"Added suffix: {suffix}")
            elif cmd[0] == 'log':
                component = LoggingDecorator(component)
                print("Added logging")
            elif cmd[0] == 'run':
                print(f"Result: {component.operation()}")
            elif cmd[0] == 'reset':
                component = SimpleComponent()
                print("Reset")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()