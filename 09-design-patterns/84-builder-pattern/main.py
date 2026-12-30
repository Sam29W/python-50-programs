"""
Builder Pattern - Complex Object Construction

The Builder pattern separates the construction of a complex object from its
representation, allowing the same construction process to create different representations.
"""

from abc import ABC, abstractmethod
from typing: List, Optional, Dict, Any
from dataclasses import dataclass, field
from enum import Enum


# Product
@dataclass
class Computer:
    """Complex product with many optional parts."""
    cpu: str = ""
    ram: str = ""
    storage: str = ""
    gpu: str = ""
    motherboard: str = ""
    power_supply: str = ""
    case: str = ""
    cooling: str = ""
    os: str = ""
    peripherals: List[str] = field(default_factory=list)

    def __str__(self) -> str:
        parts = []
        for key, value in self.__dict__.items():
            if value:
                if isinstance(value, list):
                    if value:
                        parts.append(f"{key}: {', '.join(value)}")
                else:
                    parts.append(f"{key}: {value}")
        return f"Computer({'; '.join(parts)})"


# Abstract Builder
class ComputerBuilder(ABC):
    """Abstract builder interface."""

    @abstractmethod
    def set_cpu(self, cpu: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_ram(self, ram: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_storage(self, storage: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_gpu(self, gpu: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_motherboard(self, motherboard: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_power_supply(self, psu: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_case(self, case: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_cooling(self, cooling: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def set_os(self, os: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def add_peripheral(self, peripheral: str) -> 'ComputerBuilder':
        pass

    @abstractmethod
    def build(self) -> Computer:
        pass


# Concrete Builder
class ConcreteComputerBuilder(ComputerBuilder):
    """Concrete builder implementation."""

    def __init__(self):
        self._computer = Computer()

    def set_cpu(self, cpu: str) -> 'ConcreteComputerBuilder':
        self._computer.cpu = cpu
        return self

    def set_ram(self, ram: str) -> 'ConcreteComputerBuilder':
        self._computer.ram = ram
        return self

    def set_storage(self, storage: str) -> 'ConcreteComputerBuilder':
        self._computer.storage = storage
        return self

    def set_gpu(self, gpu: str) -> 'ConcreteComputerBuilder':
        self._computer.gpu = gpu
        return self

    def set_motherboard(self, motherboard: str) -> 'ConcreteComputerBuilder':
        self._computer.motherboard = motherboard
        return self

    def set_power_supply(self, psu: str) -> 'ConcreteComputerBuilder':
        self._computer.power_supply = psu
        return self

    def set_case(self, case: str) -> 'ConcreteComputerBuilder':
        self._computer.case = case
        return self

    def set_cooling(self, cooling: str) -> 'ConcreteComputerBuilder':
        self._computer.cooling = cooling
        return self

    def set_os(self, os: str) -> 'ConcreteComputerBuilder':
        self._computer.os = os
        return self

    def add_peripheral(self, peripheral: str) -> 'ConcreteComputerBuilder':
        self._computer.peripherals.append(peripheral)
        return self

    def build(self) -> Computer:
        computer = self._computer
        self._computer = Computer()  # Reset for next build
        return computer


# Director
class ComputerDirector:
    """Director that controls the construction process."""

    def __init__(self, builder: ComputerBuilder):
        self.builder = builder

    def build_gaming_pc(self) -> Computer:
        return (self.builder
                .set_cpu("Intel i9-13900K")
                .set_ram("32GB DDR5-6000")
                .set_storage("2TB NVMe SSD")
                .set_gpu("NVIDIA RTX 4090")
                .set_motherboard("Z790 Chipset")
                .set_power_supply("1000W 80+ Gold")
                .set_case("Full Tower RGB")
                .set_cooling("360mm AIO Liquid")
                .set_os("Windows 11 Pro")
                .add_peripheral("Mechanical Keyboard")
                .add_peripheral("Gaming Mouse")
                .add_peripheral("144Hz Monitor")
                .build())

    def build_office_pc(self) -> Computer:
        return (self.builder
                .set_cpu("Intel i5-13400")
                .set_ram("16GB DDR4-3200")
                .set_storage("512GB SSD")
                .set_motherboard("B760 Chipset")
                .set_power_supply("500W 80+ Bronze")
                .set_case("Micro ATX")
                .set_cooling("Stock Cooler")
                .set_os("Windows 11 Pro")
                .add_peripheral("Keyboard")
                .add_peripheral("Mouse")
                .add_peripheral("Monitor")
                .build())

    def build_workstation(self) -> Computer:
        return (self.builder
                .set_cpu("AMD Threadripper 7970X")
                .set_ram("128GB DDR5 ECC")
                .set_storage("4TB NVMe + 8TB HDD")
                .set_gpu("NVIDIA RTX 6000 Ada")
                .set_motherboard("WRX90 Chipset")
                .set_power_supply("1200W 80+ Platinum")
                .set_case("E-ATX Workstation")
                .set_cooling("Custom Loop")
                .set_os("Ubuntu 22.04 LTS")
                .add_peripheral("3x 4K Monitors")
                .add_peripheral("Graphics Tablet")
                .build())


# Fluent Builder with Validation
class ValidatedComputerBuilder(ComputerBuilder):
    """Builder with validation."""

    def __init__(self):
        self._computer = Computer()
        self._required = {'cpu', 'ram', 'storage', 'motherboard', 'power_supply', 'case'}
        self._set_fields = set()

    def set_cpu(self, cpu: str) -> 'ValidatedComputerBuilder':
        if not cpu:
            raise ValueError("CPU is required")
        self._computer.cpu = cpu
        self._set_fields.add('cpu')
        return self

    def set_ram(self, ram: str) -> 'ValidatedComputerBuilder':
        if not ram:
            raise ValueError("RAM is required")
        self._computer.ram = ram
        self._set_fields.add('ram')
        return self

    def set_storage(self, storage: str) -> 'ValidatedComputerBuilder':
        if not storage:
            raise ValueError("Storage is required")
        self._computer.storage = storage
        self._set_fields.add('storage')
        return self

    def set_motherboard(self, motherboard: str) -> 'ValidatedComputerBuilder':
        if not motherboard:
            raise ValueError("Motherboard is required")
        self._computer.motherboard = motherboard
        self._set_fields.add('motherboard')
        return self

    def set_power_supply(self, psu: str) -> 'ValidatedComputerBuilder':
        if not psu:
            raise ValueError("Power supply is required")
        self._computer.power_supply = psu
        self._set_fields.add('power_supply')
        return self

    def set_case(self, case: str) -> 'ValidatedComputerBuilder':
        if not case:
            raise ValueError("Case is required")
        self._computer.case = case
        self._set_fields.add('case')
        return self

    def set_gpu(self, gpu: str) -> 'ValidatedComputerBuilder':
        self._computer.gpu = gpu
        return self

    def set_cooling(self, cooling: str) -> 'ValidatedComputerBuilder':
        self._computer.cooling = cooling
        return self

    def set_os(self, os: str) -> 'ValidatedComputerBuilder':
        self._computer.os = os
        return self

    def add_peripheral(self, peripheral: str) -> 'ValidatedComputerBuilder':
        self._computer.peripherals.append(peripheral)
        return self

    def build(self) -> Computer:
        missing = self._required - self._set_fields
        if missing:
            raise ValueError(f"Missing required fields: {missing}")
        computer = self._computer
        self._computer = Computer()
        self._set_fields.clear()
        return computer


# Builder for Different Representations (HTML, JSON, etc.)
class ComputerSpecBuilder:
    """Builder that produces different output formats."""

    def __init__(self):
        self.specs: Dict[str, Any] = {}

    def cpu(self, value: str) -> 'ComputerSpecBuilder':
        self.specs['cpu'] = value
        return self

    def ram(self, value: str) -> 'ComputerSpecBuilder':
        self.specs['ram'] = value
        return self

    def storage(self, value: str) -> 'ComputerSpecBuilder':
        self.specs['storage'] = value
        return self

    def gpu(self, value: str) -> 'ComputerSpecBuilder':
        self.specs['gpu'] = value
        return self

    def build_html(self) -> str:
        html = "<div class='computer-spec'>"
        for key, value in self.specs.items():
            html += f"<div class='spec'><span class='label'>{key}</span><span class='value'>{value}</span></div>"
        html += "</div>"
        return html

    def build_json(self) -> str:
        import json
        return json.dumps(self.specs, indent=2)

    def build_text(self) -> str:
        lines = ["Computer Specification:"]
        for key, value in self.specs.items():
            lines.append(f"  {key.capitalize()}: {value}")
        return "\n".join(lines)


# Builder with Predefined Configurations
class PresetComputerBuilder(ComputerBuilder):
    """Builder with preset configurations."""

    def __init__(self):
        self._computer = Computer()
        self._presets = {
            'minimal': {
                'cpu': 'Intel i3', 'ram': '8GB', 'storage': '256GB SSD',
                'motherboard': 'H610', 'power_supply': '300W', 'case': 'Mini ITX'
            },
            'balanced': {
                'cpu': 'Intel i5', 'ram': '16GB', 'storage': '1TB SSD',
                'motherboard': 'B760', 'power_supply': '600W', 'case': 'Mid Tower'
            },
            'high_end': {
                'cpu': 'Intel i7', 'ram': '32GB', 'storage': '2TB NVMe',
                'motherboard': 'Z790', 'power_supply': '850W', 'case': 'Full Tower'
            }
        }

    def apply_preset(self, preset_name: str) -> 'PresetComputerBuilder':
        if preset_name not in self._presets:
            raise ValueError(f"Unknown preset: {preset_name}")
        preset = self._presets[preset_name]
        for key, value in preset.items():
            setattr(self._computer, key, value)
        return self

    def set_cpu(self, cpu: str) -> 'PresetComputerBuilder':
        self._computer.cpu = cpu
        return self

    def set_ram(self, ram: str) -> 'PresetComputerBuilder':
        self._computer.ram = ram
        return self

    def set_storage(self, storage: str) -> 'PresetComputerBuilder':
        self._computer.storage = storage
        return self

    def set_gpu(self, gpu: str) -> 'PresetComputerBuilder':
        self._computer.gpu = gpu
        return self

    def set_motherboard(self, motherboard: str) -> 'PresetComputerBuilder':
        self._computer.motherboard = motherboard
        return self

    def set_power_supply(self, psu: str) -> 'PresetComputerBuilder':
        self._computer.power_supply = psu
        return self

    def set_case(self, case: str) -> 'PresetComputerBuilder':
        self._computer.case = case
        return self

    def set_cooling(self, cooling: str) -> 'PresetComputerBuilder':
        self._computer.cooling = cooling
        return self

    def set_os(self, os: str) -> 'PresetComputerBuilder':
        self._computer.os = os
        return self

    def add_peripheral(self, peripheral: str) -> 'PresetComputerBuilder':
        self._computer.peripherals.append(peripheral)
        return self

    def build(self) -> Computer:
        computer = self._computer
        self._computer = Computer()
        return computer


def demo_basic_builder():
    print("--- Basic Builder ---")

    builder = ConcreteComputerBuilder()
    computer = (builder
                .set_cpu("Intel i7-13700K")
                .set_ram("32GB DDR5")
                .set_storage("1TB NVMe SSD")
                .set_gpu("RTX 4070")
                .set_motherboard("Z790")
                .set_power_supply("750W")
                .set_case("Mid Tower")
                .set_cooling("Air Cooler")
                .set_os("Windows 11")
                .add_peripheral("Keyboard")
                .add_peripheral("Mouse")
                .build())

    print(computer)


def demo_director():
    print("\n--- Director ---")

    builder = ConcreteComputerBuilder()
    director = ComputerDirector(builder)

    print("Gaming PC:")
    gaming = director.build_gaming_pc()
    print(gaming)

    print("\nOffice PC:")
    office = director.build_office_pc()
    print(office)

    print("\nWorkstation:")
    workstation = director.build_workstation()
    print(workstation)


def demo_validated_builder():
    print("\n--- Validated Builder ---")

    builder = ValidatedComputerBuilder()

    try:
        computer = (builder
                    .set_cpu("Intel i5")
                    .set_ram("16GB")
                    .set_storage("512GB SSD")
                    .set_motherboard("B760")
                    .set_power_supply("500W")
                    .set_case("Mid Tower")
                    .build())
        print("Valid build:", computer)
    except ValueError as e:
        print(f"Validation error: {e}")

    # Try without required fields
    builder2 = ValidatedComputerBuilder()
    try:
        builder2.set_cpu("Intel i5").build()
    except ValueError as e:
        print(f"Expected error: {e}")


def demo_spec_builder():
    print("\n--- Specification Builder (Multiple Formats) ---")

    builder = ComputerSpecBuilder()
    builder.cpu("AMD Ryzen 9 7950X").ram("64GB DDR5").storage("2TB NVMe").gpu("RTX 4080")

    print("HTML:")
    print(builder.build_html())

    print("\nJSON:")
    print(builder.build_json())

    print("\nText:")
    print(builder.build_text())


def demo_preset_builder():
    print("\n--- Preset Builder ---")

    builder = PresetComputerBuilder()

    for preset in ['minimal', 'balanced', 'high_end']:
        computer = builder.apply_preset(preset).build()
        print(f"\n{preset.capitalize()} preset:")
        print(computer)

    # Customize preset
    custom = (builder
              .apply_preset('balanced')
              .set_gpu("RTX 4060")
              .set_os("Linux Mint")
              .build())
    print("\nCustomized balanced:")
    print(custom)


def demo_step_by_step():
    print("\n--- Step-by-Step Construction ---")

    # Show how builder allows step-by-step construction
    builder = ConcreteComputerBuilder()

    # Step 1: Choose CPU
    builder.set_cpu("Intel i5-13600K")
    print(f"After CPU: {builder._computer.cpu}")

    # Step 2: Choose RAM (depends on CPU/motherboard)
    builder.set_ram("32GB DDR5-5600")
    print(f"After RAM: {builder._computer.ram}")

    # Step 3: Choose compatible motherboard
    builder.set_motherboard("Z790")
    print(f"After Motherboard: {builder._computer.motherboard}")

    # Continue...
    computer = (builder
                .set_storage("1TB NVMe")
                .set_power_supply("750W")
                .set_case("Mid Tower")
                .build())

    print(f"Final: {computer}")


def main():
    print("=" * 60)
    print("BUILDER PATTERN")
    print("=" * 60)

    demo_basic_builder()
    demo_director()
    demo_validated_builder()
    demo_spec_builder()
    demo_preset_builder()
    demo_step_by_step()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try builder (or press Enter to skip):")
    try:
        builder = ConcreteComputerBuilder()

        while True:
            print("\nCommands:")
            print("  cpu value")
            print("  ram value")
            print("  storage value")
            print("  gpu value")
            print("  build - construct computer")
            print("  reset - start over")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'cpu':
                builder.set_cpu(' '.join(cmd[1:]))
                print(f"CPU set")
            elif cmd[0] == 'ram':
                builder.set_ram(' '.join(cmd[1:]))
                print(f"RAM set")
            elif cmd[0] == 'storage':
                builder.set_storage(' '.join(cmd[1:]))
                print(f"Storage set")
            elif cmd[0] == 'gpu':
                builder.set_gpu(' '.join(cmd[1:]))
                print(f"GPU set")
            elif cmd[0] == 'build':
                computer = builder.build()
                print(f"Built: {computer}")
            elif cmd[0] == 'reset':
                builder = ConcreteComputerBuilder()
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