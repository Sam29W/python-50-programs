"""
Abstract Factory Pattern - Families of Related Objects

The Abstract Factory pattern provides an interface for creating families of
related or dependent objects without specifying their concrete classes.
"""

from abc import ABC, abstractmethod
from typing: Dict, Type
from dataclasses import dataclass
from enum import Enum


# Abstract Products
class Button(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

    @abstractmethod
    def click(self) -> None:
        pass


class Checkbox(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

    @abstractmethod
    def toggle(self) -> None:
        pass


class TextField(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

    @abstractmethod
    def set_text(self, text: str) -> None:
        pass


# Concrete Products - Windows Style
class WindowsButton(Button):
    def render(self) -> str:
        return "[Windows Button]"

    def click(self) -> None:
        print("Windows button clicked")


class WindowsCheckbox(Checkbox):
    def __init__(self):
        self.checked = False

    def render(self) -> str:
        return f"[☐] Windows Checkbox" if not self.checked else f"[☑] Windows Checkbox"

    def toggle(self) -> None:
        self.checked = not self.checked
        print(f"Windows checkbox: {'checked' if self.checked else 'unchecked'}")


class WindowsTextField(TextField):
    def __init__(self):
        self.text = ""

    def render(self) -> str:
        return f"[Windows TextField: '{self.text}']"

    def set_text(self, text: str) -> None:
        self.text = text
        print(f"Windows textfield set to: {text}")


# Concrete Products - Mac Style
class MacButton(Button):
    def render(self) -> str:
        return "(Mac Button)"

    def click(self) -> None:
        print("Mac button clicked")


class MacCheckbox(Checkbox):
    def __init__(self):
        self.checked = False

    def render(self) -> str:
        return f"(☐) Mac Checkbox" if not self.checked else f"(☑) Mac Checkbox"

    def toggle(self) -> None:
        self.checked = not self.checked
        print(f"Mac checkbox: {'checked' if self.checked else 'unchecked'}")


class MacTextField(TextField):
    def __init__(self):
        self.text = ""

    def render(self) -> str:
        return f"(Mac TextField: '{self.text}')"

    def set_text(self, text: str) -> None:
        self.text = text
        print(f"Mac textfield set to: {text}")


# Concrete Products - Linux Style
class LinuxButton(Button):
    def render(self) -> str:
        return "<Linux Button>"

    def click(self) -> None:
        print("Linux button clicked")


class LinuxCheckbox(Checkbox):
    def __init__(self):
        self.checked = False

    def render(self) -> str:
        return f"<☐> Linux Checkbox" if not self.checked else f"<☑> Linux Checkbox"

    def toggle(self) -> None:
        self.checked = not self.checked
        print(f"Linux checkbox: {'checked' if self.checked else 'unchecked'}")


class LinuxTextField(TextField):
    def __init__(self):
        self.text = ""

    def render(self) -> str:
        return f"<Linux TextField: '{self.text}'>"

    def set_text(self, text: str) -> None:
        self.text = text
        print(f"Linux textfield set to: {text}")


# Abstract Factory
class GUIFactory(ABC):
    """Abstract factory for GUI components."""

    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass

    @abstractmethod
    def create_textfield(self) -> TextField:
        pass


# Concrete Factories
class WindowsFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()

    def create_textfield(self) -> TextField:
        return WindowsTextField()


class MacFactory(GUIFactory):
    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()

    def create_textfield(self) -> TextField:
        return MacTextField()


class LinuxFactory(GUIFactory):
    def create_button(self) -> Button:
        return LinuxButton()

    def create_checkbox(self) -> Checkbox:
        return LinuxCheckbox()

    def create_textfield(self) -> TextField:
        return LinuxTextField()


# Client Code
class Application:
    """Application that uses abstract factory."""

    def __init__(self, factory: GUIFactory):
        self.factory = factory
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()
        self.textfield = factory.create_textfield()

    def render_ui(self) -> None:
        print("Rendering UI:")
        print(f"  {self.button.render()}")
        print(f"  {self.checkbox.render()}")
        print(f"  {self.textfield.render()}")

    def interact(self) -> None:
        self.button.click()
        self.checkbox.toggle()
        self.textfield.set_text("Hello Abstract Factory")


# Abstract Factory with Registration
class ComponentFactory:
    """Configurable factory with registration."""

    def __init__(self):
        self._factories: Dict[str, Type[GUIFactory]] = {}

    def register(self, name: str, factory_class: Type[GUIFactory]) -> None:
        self._factories[name.lower()] = factory_class

    def create(self, name: str) -> GUIFactory:
        if name.lower() not in self._factories:
            raise ValueError(f"Unknown factory: {name}")
        return self._factories[name.lower()]()


# Example: Database Abstract Factory
class DatabaseConnection(ABC):
    @abstractmethod
    def connect(self) -> str:
        pass


class DatabaseTransaction(ABC):
    @abstractmethod
    def begin(self) -> str:
        pass

    @abstractmethod
    def commit(self) -> str:
        pass

    @abstractmethod
    def rollback(self) -> str:
        pass


class MySQLConnection(DatabaseConnection):
    def connect(self) -> str:
        return "MySQL Connected"


class MySQLTransaction(DatabaseTransaction):
    def begin(self) -> str:
        return "MySQL Transaction Started"

    def commit(self) -> str:
        return "MySQL Committed"

    def rollback(self) -> str:
        return "MySQL Rolled Back"


class PostgreSQLConnection(DatabaseConnection):
    def connect(self) -> str:
        return "PostgreSQL Connected"


class PostgreSQLTransaction(DatabaseTransaction):
    def begin(self) -> str:
        return "PostgreSQL Transaction Started"

    def commit(self) -> str:
        return "PostgreSQL Committed"

    def rollback(self) -> str:
        return "PostgreSQL Rolled Back"


class DatabaseFactory(ABC):
    @abstractmethod
    def create_connection(self) -> DatabaseConnection:
        pass

    @abstractmethod
    def create_transaction(self) -> DatabaseTransaction:
        pass


class MySQLFactory(DatabaseFactory):
    def create_connection(self) -> DatabaseConnection:
        return MySQLConnection()

    def create_transaction(self) -> DatabaseTransaction:
        return MySQLTransaction()


class PostgreSQLFactory(DatabaseFactory):
    def create_connection(self) -> DatabaseConnection:
        return PostgreSQLConnection()

    def create_transaction(self) -> DatabaseTransaction:
        return PostgreSQLTransaction()


def demo_gui_factory():
    print("--- GUI Abstract Factory ---")

    factories = {
        'windows': WindowsFactory(),
        'mac': MacFactory(),
        'linux': LinuxFactory(),
    }

    for name, factory in factories.items():
        print(f"\n{name.capitalize()} UI:")
        app = Application(factory)
        app.render_ui()
        app.interact()


def demo_database_factory():
    print("\n--- Database Abstract Factory ---")

    factories = {
        'mysql': MySQLFactory(),
        'postgresql': PostgreSQLFactory(),
    }

    for name, factory in factories.items():
        print(f"\n{name.capitalize()}:")
        conn = factory.create_connection()
        trans = factory.create_transaction()

        print(f"  {conn.connect()}")
        print(f"  {trans.begin()}")
        print(f"  {trans.commit()}")


def demo_configurable_factory():
    print("\n--- Configurable Factory ---")

    registry = ComponentFactory()
    registry.register('windows', WindowsFactory)
    registry.register('mac', MacFactory)
    registry.register('linux', LinuxFactory)

    for name in ['windows', 'mac', 'linux']:
        factory = registry.create(name)
        app = Application(factory)
        print(f"\n{name.capitalize()}:")
        app.render_ui()


def demo_factory_with_families():
    print("\n--- Abstract Factory with Multiple Families ---")

    class Theme(Enum):
        LIGHT = "light"
        DARK = "dark"

    class ColorScheme(ABC):
        @abstractmethod
        def get_bg_color(self) -> str:
            pass

        @abstractmethod
        def get_text_color(self) -> str:
            pass

    class LightColors(ColorScheme):
        def get_bg_color(self) -> str:
            return "#FFFFFF"
        def get_text_color(self) -> str:
            return "#000000"

    class DarkColors(ColorScheme):
        def get_bg_color(self) -> str:
            return "#1E1E1E"
        def get_text_color(self) -> str:
            return "#FFFFFF"

    class Font(ABC):
        @abstractmethod
        def get_name(self) -> str:
            pass

    class SansSerif(Font):
        def get_name(self) -> str:
            return "Arial"

    class Serif(Font):
        def get_name(self) -> str:
            return "Times New Roman"

    class ThemeFactory(ABC):
        @abstractmethod
        def create_colors(self) -> ColorScheme:
            pass

        @abstractmethod
        def create_font(self) -> Font:
            pass

    class LightThemeFactory(ThemeFactory):
        def create_colors(self) -> ColorScheme:
            return LightColors()

        def create_font(self) -> Font:
            return SansSerif()

    class DarkThemeFactory(ThemeFactory):
        def create_colors(self) -> ColorScheme:
            return DarkColors()

        def create_font(self) -> Font:
            return Serif()

    for theme_name, factory_class in [('light', LightThemeFactory), ('dark', DarkThemeFactory)]:
        factory = factory_class()
        colors = factory.create_colors()
        font = factory.create_font()

        print(f"\n{theme_name.capitalize()} Theme:")
        print(f"  Background: {colors.get_bg_color()}")
        print(f"  Text: {colors.get_text_color()}")
        print(f"  Font: {font.get_name()}")


def main():
    print("=" * 60)
    print("ABSTRACT FACTORY PATTERN")
    print("=" * 60)

    demo_gui_factory()
    demo_database_factory()
    demo_configurable_factory()
    demo_factory_with_families()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try abstract factory (or press Enter to skip):")
    try:
        registry = ComponentFactory()
        registry.register('windows', WindowsFactory)
        registry.register('mac', MacFactory)

        while True:
            print("\nCommands:")
            print("  ui name - create UI with factory")
            print("  db name - create database with factory")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'ui':
                factory = registry.create(cmd[1])
                app = Application(factory)
                app.render_ui()
            elif cmd[0] == 'db':
                factory_class = {'mysql': MySQLFactory, 'postgresql': PostgreSQLFactory}[cmd[1]]
                factory = factory_class()
                conn = factory.create_connection()
                print(f"  {conn.connect()}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()