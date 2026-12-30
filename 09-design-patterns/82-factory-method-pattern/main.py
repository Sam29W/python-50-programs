"""
Factory Method Pattern - Object Creation Delegation

The Factory Method pattern defines an interface for creating objects but lets
subclasses decide which class to instantiate.
"""

from abc import ABC, abstractmethod
from typing import Dict, Type, Optional
from dataclasses import dataclass
from enum import Enum


# Product Interface
class Document(ABC):
    """Abstract product."""

    @abstractmethod
    def open(self) -> None:
        pass

    @abstractmethod
    def save(self) -> None:
        pass

    @abstractmethod
    def close(self) -> None:
        pass


# Concrete Products
class WordDocument(Document):
    def __init__(self, filename: str):
        self.filename = filename

    def open(self):
        print(f"Opening Word document: {self.filename}")

    def save(self):
        print(f"Saving Word document: {self.filename}")

    def close(self):
        print(f"Closing Word document: {self.filename}")


class PdfDocument(Document):
    def __init__(self, filename: str):
        self.filename = filename

    def open(self):
        print(f"Opening PDF document: {self.filename}")

    def save(self):
        print(f"Saving PDF document: {self.filename}")

    def close(self):
        print(f"Closing PDF document: {self.filename}")


class ExcelDocument(Document):
    def __init__(self, filename: str):
        self.filename = filename

    def open(self):
        print(f"Opening Excel spreadsheet: {self.filename}")

    def save(self):
        print(f"Saving Excel spreadsheet: {self.filename}")

    def close(self):
        print(f"Closing Excel spreadsheet: {self.filename}")


# Creator (Factory) - Abstract
class DocumentCreator(ABC):
    """Abstract creator with factory method."""

    @abstractmethod
    def create_document(self, filename: str) -> Document:
        pass

    def new_document(self, filename: str) -> Document:
        """Template method using factory method."""
        doc = self.create_document(filename)
        doc.open()
        return doc


# Concrete Creators
class WordCreator(DocumentCreator):
    def create_document(self, filename: str) -> Document:
        return WordDocument(filename)


class PdfCreator(DocumentCreator):
    def create_document(self, filename: str) -> Document:
        return PdfDocument(filename)


class ExcelCreator(DocumentCreator):
    def create_document(self, filename: str) -> Document:
        return ExcelDocument(filename)


# Parameterized Factory Method
class DocumentFactory:
    """Factory with registration for extensibility."""

    def __init__(self):
        self._creators: Dict[str, Type[Document]] = {}

    def register(self, extension: str, creator_class: Type[Document]) -> None:
        self._creators[extension.lower()] = creator_class

    def create(self, filename: str) -> Document:
        ext = filename.split('.')[-1].lower()
        if ext not in self._creators:
            raise ValueError(f"Unsupported format: {ext}")
        return self._creators[ext](filename)


# Factory Method with Dependency Injection
class Application:
    """Application using factory method."""

    def __init__(self, creator: DocumentCreator):
        self.creator = creator
        self.documents: list = []

    def create_new(self, filename: str) -> Document:
        doc = self.creator.new_document(filename)
        self.documents.append(doc)
        return doc


# Example: Logger Factory
class Logger(ABC):
    @abstractmethod
    def log(self, message: str) -> None:
        pass


class ConsoleLogger(Logger):
    def log(self, message: str):
        print(f"[CONSOLE] {message}")


class FileLogger(Logger):
    def __init__(self, filepath: str):
        self.filepath = filepath

    def log(self, message: str):
        with open(self.filepath, 'a') as f:
            f.write(f"{message}\n")
        print(f"[FILE:{self.filepath}] {message}")


class RemoteLogger(Logger):
    def __init__(self, endpoint: str):
        self.endpoint = endpoint

    def log(self, message: str):
        print(f"[REMOTE:{self.endpoint}] {message}")


class LoggerFactory:
    @staticmethod
    def create_logger(logger_type: str, **kwargs) -> Logger:
        if logger_type == "console":
            return ConsoleLogger()
        elif logger_type == "file":
            return FileLogger(kwargs.get('filepath', 'app.log'))
        elif logger_type == "remote":
            return RemoteLogger(kwargs.get('endpoint', 'http://logs.example.com'))
        else:
            raise ValueError(f"Unknown logger type: {logger_type}")


# Example: Database Connection Factory
class DatabaseConnection(ABC):
    @abstractmethod
    def connect(self) -> None:
        pass

    @abstractmethod
    def execute(self, query: str) -> list:
        pass


class MySQLConnection(DatabaseConnection):
    def __init__(self, host: str, port: int, database: str):
        self.host = host
        self.port = port
        self.database = database

    def connect(self):
        print(f"Connecting to MySQL at {self.host}:{self.port}/{self.database}")

    def execute(self, query: str):
        print(f"MySQL executing: {query}")
        return []


class PostgreSQLConnection(DatabaseConnection):
    def __init__(self, host: str, port: int, database: str):
        self.host = host
        self.port = port
        self.database = database

    def connect(self):
        print(f"Connecting to PostgreSQL at {self.host}:{self.port}/{self.database}")

    def execute(self, query: str):
        print(f"PostgreSQL executing: {query}")
        return []


class DatabaseConnectionFactory:
    @staticmethod
    def create(db_type: str, **config) -> DatabaseConnection:
        if db_type == "mysql":
            return MySQLConnection(**config)
        elif db_type == "postgresql":
            return PostgreSQLConnection(**config)
        else:
            raise ValueError(f"Unsupported database: {db_type}")


def demo_basic_factory_method():
    print("--- Basic Factory Method ---")

    creators = {
        'docx': WordCreator(),
        'pdf': PdfCreator(),
        'xlsx': ExcelCreator(),
    }

    files = ['report.docx', 'manual.pdf', 'data.xlsx']

    for filename in files:
        ext = filename.split('.')[-1]
        creator = creators.get(ext)
        if creator:
            doc = creator.new_document(filename)
            doc.save()
            doc.close()


def demo_parameterized_factory():
    print("\n--- Parameterized Factory ---")

    factory = DocumentFactory()
    factory.register('docx', WordDocument)
    factory.register('pdf', PdfDocument)
    factory.register('xlsx', ExcelDocument)
    factory.register('txt', WordDocument)  # Fallback

    for filename in ['report.docx', 'manual.pdf', 'data.xlsx', 'notes.txt']:
        doc = factory.create(filename)
        doc.open()
        doc.close()


def demo_application():
    print("\n--- Application with Creator ---")

    # User selects format
    format_choice = 'pdf'  # Could be user input
    creator = PdfCreator()

    app = Application(creator)
    doc = app.create_new("report.pdf")
    doc.save()


def demo_logger_factory():
    print("\n--- Logger Factory ---")

    loggers = [
        LoggerFactory.create_logger("console"),
        LoggerFactory.create_logger("file", filepath="app.log"),
        LoggerFactory.create_logger("remote", endpoint="https://logs.company.com"),
    ]

    for logger in loggers:
        logger.log("Application started")


def demo_database_factory():
    print("\n--- Database Connection Factory ---")

    mysql = DatabaseConnectionFactory.create(
        "mysql", host="localhost", port=3306, database="mydb"
    )
    pg = DatabaseConnectionFactory.create(
        "postgresql", host="localhost", port=5432, database="mydb"
    )

    for db in [mysql, pg]:
        db.connect()
        db.execute("SELECT * FROM users")


def demo_factory_with_config():
    print("\n--- Factory with Configuration ---")

    class Shape(ABC):
        @abstractmethod
        def draw(self) -> None:
            pass

    class Circle(Shape):
        def __init__(self, radius: float):
            self.radius = radius
        def draw(self):
            print(f"Drawing circle with radius {self.radius}")

    class Rectangle(Shape):
        def __init__(self, width: float, height: float):
            self.width = width
            self.height = height
        def draw(self):
            print(f"Drawing rectangle {self.width}x{self.height}")

    class Square(Shape):
        def __init__(self, side: float):
            self.side = side
        def draw(self):
            print(f"Drawing square {self.side}x{self.side}")

    class ShapeFactory:
        def create(self, shape_type: str, **params) -> Shape:
            if shape_type == "circle":
                return Circle(**params)
            elif shape_type == "rectangle":
                return Rectangle(**params)
            elif shape_type == "square":
                return Square(**params)
            raise ValueError(f"Unknown shape: {shape_type}")

    factory = ShapeFactory()

    shapes = [
        factory.create("circle", radius=5),
        factory.create("rectangle", width=10, height=5),
        factory.create("square", side=7),
    ]

    for shape in shapes:
        shape.draw()


def main():
    print("=" * 60)
    print("FACTORY METHOD PATTERN")
    print("=" * 60)

    demo_basic_factory_method()
    demo_parameterized_factory()
    demo_application()
    demo_logger_factory()
    demo_database_factory()
    demo_factory_with_config()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try factory (or press Enter to skip):")
    try:
        factory = DocumentFactory()
        factory.register('docx', WordDocument)
        factory.register('pdf', PdfDocument)

        while True:
            print("\nCommands:")
            print("  create filename - create document")
            print("  register ext class - register new type")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'create':
                doc = factory.create(cmd[1])
                doc.open()
                doc.close()
            elif cmd[0] == 'register':
                ext, cls_name = cmd[1], cmd[2]
                cls_map = {'WordDocument': WordDocument, 'PdfDocument': PdfDocument}
                factory.register(ext, cls_map[cls_name])
                print(f"Registered {ext} -> {cls_name}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()