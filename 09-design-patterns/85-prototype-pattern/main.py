"""
Prototype Pattern - Object Cloning

The Prototype pattern creates new objects by copying an existing prototype
instance, rather than creating new instances from scratch.
"""

import copy
from abc import ABC, abstractmethod
from typing: List, Dict, Any, Optional
from dataclasses import dataclass, field
from enum import Enum


# Prototype Interface
class Prototype(ABC):
    """Abstract prototype with clone method."""

    @abstractmethod
    def clone(self) -> 'Prototype':
        pass


# Concrete Prototypes
@dataclass
class Document(Prototype):
    """Document prototype."""
    title: str
    content: str
    author: str
    metadata: Dict[str, Any] = field(default_factory=dict)
    formatting: Dict[str, Any] = field(default_factory=dict)

    def clone(self) -> 'Document':
        return copy.deepcopy(self)

    def shallow_clone(self) -> 'Document':
        return copy.copy(self)

    def __str__(self) -> str:
        return f"Document('{self.title}' by {self.author})"


@dataclass
class Shape(Prototype):
    """Shape prototype."""
    type: str
    color: str
    position: tuple = (0, 0)
    properties: Dict[str, Any] = field(default_factory=dict)

    def clone(self) -> 'Shape':
        return copy.deepcopy(self)

    def move(self, x: int, y: int) -> None:
        self.position = (x, y)


class Circle(Shape):
    def __init__(self, radius: float, color: str, position: tuple = (0, 0)):
        super().__init__("circle", color, position)
        self.properties['radius'] = radius

    def clone(self) -> 'Circle':
        return copy.deepcopy(self)


class Rectangle(Shape):
    def __init__(self, width: float, height: float, color: str, position: tuple = (0, 0)):
        super().__init__("rectangle", color, position)
        self.properties['width'] = width
        self.properties['height'] = height

    def clone(self) -> 'Rectangle':
        return copy.deepcopy(self)


# Prototype Registry
class PrototypeRegistry:
    """Registry for managing prototypes."""

    def __init__(self):
        self._prototypes: Dict[str, Prototype] = {}

    def register(self, name: str, prototype: Prototype) -> None:
        self._prototypes[name] = prototype

    def unregister(self, name: str) -> None:
        if name in self._prototypes:
            del self._prototypes[name]

    def clone(self, name: str) -> Optional[Prototype]:
        if name not in self._prototypes:
            raise ValueError(f"Prototype not found: {name}")
        return self._prototypes[name].clone()

    def get_names(self) -> List[str]:
        return list(self._prototypes.keys())


# Prototype with Custom Cloning
class ConfigurableDocument(Prototype):
    """Document with custom clone behavior."""

    def __init__(self, title: str, content: str, template_id: str = None):
        self.title = title
        self.content = content
        self.template_id = template_id
        self.created_at = None
        self.version = 1
        self.collaborators: List[str] = []

    def clone(self) -> 'ConfigurableDocument':
        # Custom clone: reset version, clear collaborators, keep template_id
        new_doc = ConfigurableDocument(
            title=self.title + " (copy)",
            content=self.content,
            template_id=self.template_id
        )
        new_doc.version = 1
        new_doc.collaborators = []
        return new_doc

    def clone_as_template(self) -> 'ConfigurableDocument':
        # Clone for use as template
        new_doc = copy.deepcopy(self)
        new_doc.template_id = self.title.lower().replace(' ', '_')
        new_doc.version = 0
        return new_doc


# Prototype with Prototype Manager
class PrototypeManager:
    """Manager for prototype operations."""

    def __init__(self):
        self.registry = PrototypeRegistry()
        self.history: List[str] = []

    def create_from_prototype(self, prototype_name: str, **overrides) -> Prototype:
        obj = self.registry.clone(prototype_name)

        # Apply overrides
        for key, value in overrides.items():
            if hasattr(obj, key):
                setattr(obj, key, value)

        self.history.append(f"Cloned {prototype_name}")
        return obj

    def register_prototype(self, name: str, prototype: Prototype) -> None:
        self.registry.register(name, prototype)


# Prototype Pattern with Serialization
import json

class SerializablePrototype(Prototype):
    """Prototype that supports serialization."""

    def to_json(self) -> str:
        return json.dumps(self.__dict__, default=str)

    @classmethod
    def from_json(cls, json_str: str) -> 'SerializablePrototype':
        data = json.loads(json_str)
        obj = cls.__new__(cls)
        obj.__dict__.update(data)
        return obj

    def clone(self) -> 'SerializablePrototype':
        return copy.deepcopy(self)


@dataclass
class Report(SerializablePrototype):
    title: str
    sections: List[str] = field(default_factory=list)
    data: Dict[str, Any] = field(default_factory=dict)

    def add_section(self, section: str) -> None:
        self.sections.append(section)


# Example: Game Entity Prototype
class GameEntity(Prototype):
    def __init__(self, name: str, health: int, attack: int, defense: int, abilities: List[str] = None):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.abilities = abilities or []
        self.level = 1
        self.experience = 0

    def clone(self) -> 'GameEntity':
        return copy.deepcopy(self)

    def clone_as_enemy(self) -> 'GameEntity':
        """Clone with modifications for enemy."""
        enemy = copy.deepcopy(self)
        enemy.name = f"Enemy {self.name}"
        enemy.health = int(enemy.health * 1.5)
        enemy.attack = int(enemy.attack * 0.8)
        return enemy


class EntityFactory:
    """Factory using prototypes."""

    def __init__(self):
        self.prototypes: Dict[str, GameEntity] = {}

    def register_prototype(self, name: str, entity: GameEntity) -> None:
        self.prototypes[name] = entity

    def create_entity(self, prototype_name: str, **customizations) -> GameEntity:
        if prototype_name not in self.prototypes:
            raise ValueError(f"Unknown prototype: {prototype_name}")

        entity = self.prototypes[prototype_name].clone()

        for key, value in customizations.items():
            if hasattr(entity, key):
                setattr(entity, key, value)

        return entity


def demo_basic_prototype():
    print("--- Basic Prototype ---")

    # Create prototype
    original = Document(
        title="Original Report",
        content="This is the original content",
        author="John Doe"
    )
    original.metadata['department'] = 'Engineering'
    original.formatting['font'] = 'Arial'

    # Clone
    clone1 = original.clone()
    clone1.title = "Clone 1"
    clone1.content = "Modified content for clone 1"

    clone2 = original.shallow_clone()
    clone2.title = "Shallow Clone"
    # Shallow clone shares metadata
    clone2.metadata['department'] = 'Marketing'

    print(f"Original: {original}")
    print(f"Clone 1: {clone1}")
    print(f"Clone 2: {clone2}")
    print(f"Original metadata: {original.metadata}")
    print(f"Clone2 metadata: {clone2.metadata}")  # Same object!


def demo_registry():
    print("\n--- Prototype Registry ---")

    registry = PrototypeRegistry()

    # Register prototypes
    registry.register('report', Document(
        title="Standard Report",
        content="Standard content template",
        author="Template"
    ))
    registry.register('memo', Document(
        title="Internal Memo",
        content="Memo template",
        author="HR"
    ))
    registry.register('circle', Circle(10, "red"))
    registry.register('rectangle', Rectangle(5, 3, "blue"))

    # Clone from registry
    report1 = registry.clone('report')
    report1.title = "Q1 Report"
    report1.content = "Quarter 1 results..."

    memo1 = registry.clone('memo')
    memo1.title = "Meeting Notes"

    circle1 = registry.clone('circle')
    circle1.move(100, 100)
    circle1.properties['radius'] = 20

    print(f"Created: {report1}")
    print(f"Created: {memo1}")
    print(f"Created: {circle1}")
    print(f"Available prototypes: {registry.get_names()}")


def demo_custom_clone():
    print("\n--- Custom Clone Behavior ---")

    doc = ConfigurableDocument(
        title="Project Plan",
        content="Project plan content...",
        template_id="plan_v1"
    )
    doc.collaborators = ["Alice", "Bob"]
    doc.version = 3

    # Regular clone
    copy1 = doc.clone()
    print(f"Original version: {doc.version}")
    print(f"Clone version: {copy1.version}")
    print(f"Clone title: {copy1.title}")
    print(f"Clone collaborators: {copy1.collaborators}")
    print(f"Clone template_id: {copy1.template_id}")

    # Template clone
    template = doc.clone_as_template()
    print(f"\nTemplate version: {template.version}")
    print(f"Template ID: {template.template_id}")


def demo_prototype_manager():
    print("\n--- Prototype Manager ---")

    manager = PrototypeManager()

    # Register prototypes
    manager.register_prototype('basic_report', Document(
        title="Basic Report",
        content="Standard report template",
        author="System"
    ))
    manager.register_prototype('circle_shape', Circle(5, "blue"))

    # Create with overrides
    report = manager.create_from_prototype('basic_report', title="Custom Report", author="Manager")
    circle = manager.create_from_prototype('circle_shape', color="red", position=(10, 20))

    print(f"Created: {report}")
    print(f"Created: {circle}")
    print(f"History: {manager.history}")


def demo_serializable_prototype():
    print("\n--- Serializable Prototype ---")

    report = Report(
        title="Annual Report",
        sections=["Executive Summary", "Financials", "Outlook"],
        data={"revenue": 1000000, "expenses": 750000}
    )

    # Serialize
    json_str = report.to_json()
    print(f"JSON: {json_str[:100]}...")

    # Deserialize
    report2 = Report.from_json(json_str)
    print(f"Deserialized: {report2.title}")
    print(f"Sections: {report2.sections}")

    # Clone
    report3 = report.clone()
    report3.sections.append("Appendix")
    print(f"Original sections: {report.sections}")
    print(f"Clone sections: {report3.sections}")


def demo_game_entities():
    print("\n--- Game Entity Prototypes ---")

    factory = EntityFactory()

    # Register base prototypes
    factory.register_prototype('warrior', GameEntity(
        name="Warrior", health=100, attack=15, defense=10, abilities=["Slash", "Block"]
    ))
    factory.register_prototype('mage', GameEntity(
        name="Mage", health=60, attack=25, defense=5, abilities=["Fireball", "Shield"]
    ))
    factory.register_prototype('archer', GameEntity(
        name="Archer", health=70, attack=18, defense=7, abilities=["Aimed Shot", "Evade"]
    ))

    # Create entities from prototypes
    player_warrior = factory.create_entity('warrior', name="Player Hero", level=5)
    enemy_warrior = factory.create_entity('warrior')
    boss_mage = factory.create_entity('mage', name="Boss Mage", health=500, attack=50, level=10)

    print(f"Player: {player_warrior.name}, HP: {player_warrior.health}, Level: {player_warrior.level}")
    print(f"Enemy: {enemy_warrior.name}, HP: {enemy_warrior.health}")
    print(f"Boss: {boss_mage.name}, HP: {boss_mage.health}, Attack: {boss_mage.attack}")


def demo_performance():
    print("\n--- Performance Comparison ---")

    import time

    # Create prototype
    prototype = Document(
        title="Template",
        content="x" * 10000,
        author="Test",
        metadata={f"key_{i}": f"value_{i}" for i in range(100)}
    )

    # Time cloning
    start = time.time()
    clones = [prototype.clone() for _ in range(1000)]
    clone_time = time.time() - start

    # Time creation from scratch
    start = time.time()
    new_docs = [Document("Template", "x" * 10000, "Test", {f"key_{i}": f"value_{i}" for i in range(100)}) for _ in range(1000)]
    create_time = time.time() - start

    print(f"Clone 1000 objects: {clone_time:.4f}s")
    print(f"Create 1000 objects: {create_time:.4f}s")
    print(f"Speedup: {create_time/clone_time:.1f}x")


def main():
    print("=" * 60)
    print("PROTOTYPE PATTERN")
    print("=" * 60)

    demo_basic_prototype()
    demo_registry()
    demo_custom_clone()
    demo_prototype_manager()
    demo_serializable_prototype()
    demo_game_entities()
    demo_performance()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try prototype (or press Enter to skip):")
    try:
        registry = PrototypeRegistry()
        registry.register('doc', Document("Template", "Content", "Author"))
        registry.register('circle', Circle(10, "red"))

        while True:
            print("\nCommands:")
            print("  clone name [key=value ...]")
            print("  register name type [params]")
            print("  list")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'clone':
                name = cmd[1]
                obj = registry.clone(name)
                for param in cmd[2:]:
                    k, v = param.split('=')
                    if hasattr(obj, k):
                        setattr(obj, k, v)
                print(f"Cloned: {obj}")
            elif cmd[0] == 'register':
                name = cmd[1]
                ptype = cmd[2]
                if ptype == 'doc':
                    registry.register(name, Document("New", "Content", "Author"))
                elif ptype == 'circle':
                    registry.register(name, Circle(5, "blue"))
                print(f"Registered {name}")
            elif cmd[0] == 'list':
                print(registry.get_names())
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()