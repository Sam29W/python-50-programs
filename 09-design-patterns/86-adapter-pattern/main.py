"""
Adapter Pattern - Interface Compatibility

The Adapter pattern allows incompatible interfaces to work together by
wrapping one interface to match another.
"""

from abc import ABC, abstractmethod
from typing: List, Dict, Any, Optional
from dataclasses import dataclass
import json
import xml.etree.ElementTree as ET


# Target Interface (what client expects)
class MediaPlayer(ABC):
    @abstractmethod
    def play_audio(self, filename: str) -> None:
        pass

    @abstractmethod
    def play_video(self, filename: str) -> None:
        pass


# Adaptee (existing incompatible interface)
class AdvancedMediaPlayer(ABC):
    @abstractmethod
    def play_mp3(self, filename: str) -> None:
        pass

    @abstractmethod
    def play_mp4(self, filename: str) -> None:
        pass

    @abstractmethod
    def play_vlc(self, filename: str) -> None:
        pass


# Concrete Adaptee
class VlcPlayer(AdvancedMediaPlayer):
    def play_mp3(self, filename: str):
        print(f"Playing MP3 (VLC): {filename}")

    def play_mp4(self, filename: str):
        print(f"Playing MP4 (VLC): {filename}")

    def play_vlc(self, filename: str):
        print(f"Playing VLC: {filename}")


class Mp4Player(AdvancedMediaPlayer):
    def play_mp3(self, filename: str):
        print(f"Playing MP3 (MP4 Player): {filename}")

    def play_mp4(self, filename: str):
        print(f"Playing MP4 (MP4 Player): {filename}")

    def play_vlc(self, filename: str):
        print(f"Cannot play VLC in MP4 Player: {filename}")


# Adapter (Class Adapter using inheritance)
class MediaAdapter(AdvancedMediaPlayer, MediaPlayer):
    """Adapter that implements MediaPlayer using AdvancedMediaPlayer."""

    def __init__(self, player: AdvancedMediaPlayer):
        self._player = player

    # MediaPlayer interface
    def play_audio(self, filename: str) -> None:
        if filename.endswith('.mp3'):
            self._player.play_mp3(filename)
        elif filename.endswith('.vlc'):
            self._player.play_vlc(filename)
        else:
            print(f"Unsupported audio format: {filename}")

    def play_video(self, filename: str) -> None:
        if filename.endswith('.mp4'):
            self._player.play_mp4(filename)
        elif filename.endswith('.vlc'):
            self._player.play_vlc(filename)
        else:
            print(f"Unsupported video format: {filename}")

    # AdvancedMediaPlayer interface (delegated)
    def play_mp3(self, filename: str) -> None:
        self._player.play_mp3(filename)

    def play_mp4(self, filename: str) -> None:
        self._player.play_mp4(filename)

    def play_vlc(self, filename: str) -> None:
        self._player.play_vlc(filename)


# Object Adapter (Composition-based)
class MediaPlayerAdapter(MediaPlayer):
    """Object adapter using composition."""

    def __init__(self, advanced_player: AdvancedMediaPlayer):
        self._advanced_player = advanced_player

    def play_audio(self, filename: str) -> None:
        if filename.endswith('.mp3'):
            self._advanced_player.play_mp3(filename)
        elif filename.endswith('.vlc'):
            self._advanced_player.play_vlc(filename)
        else:
            # Try to play as mp3
            self._advanced_player.play_mp3(filename)

    def play_video(self, filename: str) -> None:
        if filename.endswith('.mp4'):
            self._advanced_player.play_mp4(filename)
        elif filename.endswith('.vlc'):
            self._advanced_player.play_vlc(filename)
        else:
            self._advanced_player.play_mp4(filename)


# Data Format Adapters
class DataExporter(ABC):
    @abstractmethod
    def export(self, data: List[Dict]) -> str:
        pass


class JsonExporter(DataExporter):
    def export(self, data: List[Dict]) -> str:
        return json.dumps(data, indent=2)


class XmlExporter(DataExporter):
    def export(self, data: List[Dict]) -> str:
        root = ET.Element("data")
        for item in data:
            elem = ET.SubElement(root, "item")
            for key, value in item.items():
                child = ET.SubElement(elem, key)
                child.text = str(value)
        return ET.tostring(root, encoding='unicode')


class CsvExporter(DataExporter):
    def export(self, data: List[Dict]) -> str:
        if not data:
            return ""
        import csv
        from io import StringIO
        output = StringIO()
        writer = csv.DictWriter(output, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
        return output.getvalue()


class DataExporterAdapter:
    """Adapter for unified export interface."""

    def __init__(self, exporter: DataExporter):
        self._exporter = exporter

    def export(self, data: List[Dict], format: str = None) -> str:
        return self._exporter.export(data)


# Legacy System Adapter
class LegacyPaymentSystem:
    """Legacy system with old interface."""

    def make_payment_legacy(self, card_number: str, amount_cents: int, currency_code: str) -> bool:
        print(f"Legacy: Charging {amount_cents/100} {currency_code} to card {card_number[-4:]}")
        return True

    def refund_legacy(self, transaction_id: str, amount_cents: int) -> bool:
        print(f"Legacy: Refunding {amount_cents/100} for transaction {transaction_id}")
        return True


class ModernPaymentGateway:
    """Modern interface expected by new code."""

    def charge(self, amount: float, currency: str, card_token: str) -> Dict:
        raise NotImplementedError

    def refund(self, transaction_id: str, amount: float) -> Dict:
        raise NotImplementedError


class PaymentAdapter(ModernPaymentGateway):
    """Adapter from legacy to modern payment interface."""

    def __init__(self, legacy: LegacyPaymentSystem):
        self._legacy = legacy

    def charge(self, amount: float, currency: str, card_token: str) -> Dict:
        # Convert modern interface to legacy
        amount_cents = int(amount * 100)
        success = self._legacy.make_payment_legacy(card_token, amount_cents, currency)

        return {
            "success": success,
            "transaction_id": f"txn_{hash(card_token)}",
            "amount": amount,
            "currency": currency
        }

    def refund(self, transaction_id: str, amount: float) -> Dict:
        amount_cents = int(amount * 100)
        success = self._legacy.refund_legacy(transaction_id, amount_cents)

        return {
            "success": success,
            "transaction_id": transaction_id,
            "amount": amount
        }


# Database Adapter
class DatabaseInterface(ABC):
    @abstractmethod
    def query(self, sql: str) -> List[Dict]:
        pass

    @abstractmethod
    def execute(self, sql: str) -> int:
        pass


class MySQLDatabase(DatabaseInterface):
    def query(self, sql: str) -> List[Dict]:
        print(f"MySQL Query: {sql}")
        return [{"id": 1, "name": "MySQL User"}]

    def execute(self, sql: str) -> int:
        print(f"MySQL Execute: {sql}")
        return 1


class PostgreSQLDatabase:
    """Incompatible interface."""

    def run_query(self, sql: str) -> List[tuple]:
        print(f"PostgreSQL Query: {sql}")
        return [(1, "PostgreSQL User")]

    def run_command(self, sql: str) -> int:
        print(f"PostgreSQL Command: {sql}")
        return 1


class PostgresAdapter(DatabaseInterface):
    """Adapter for PostgreSQL."""

    def __init__(self, pg: PostgreSQLDatabase):
        self._pg = pg

    def query(self, sql: str) -> List[Dict]:
        rows = self._pg.run_query(sql)
        # Convert tuples to dicts
        return [{"id": row[0], "name": row[1]} for row in rows]

    def execute(self, sql: str) -> int:
        return self._pg.run_command(sql)


# Third-party Library Adapter
class ThirdPartyLogger:
    """Third-party logger with different interface."""

    def log_message(self, level: int, message: str) -> None:
        levels = {1: "DEBUG", 2: "INFO", 3: "WARN", 4: "ERROR"}
        print(f"[ThirdParty:{levels.get(level, 'UNK')}] {message}")


class LoggerInterface(ABC):
    @abstractmethod
    def debug(self, msg: str) -> None:
        pass

    @abstractmethod
    def info(self, msg: str) -> None:
        pass

    @abstractmethod
    def warning(self, msg: str) -> None:
        pass

    @abstractmethod
    def error(self, msg: str) -> None:
        pass


class LoggerAdapter(LoggerInterface):
    """Adapter for third-party logger."""

    def __init__(self, logger: ThirdPartyLogger):
        self._logger = logger

    def debug(self, msg: str) -> None:
        self._logger.log_message(1, msg)

    def info(self, msg: str) -> None:
        self._logger.log_message(2, msg)

    def warning(self, msg: str) -> None:
        self._logger.log_message(3, msg)

    def error(self, msg: str) -> None:
        self._logger.log_message(4, msg)


def demo_media_adapter():
    print("--- Media Player Adapter ---")

    # Using class adapter
    vlc = VlcPlayer()
    adapter = MediaAdapter(vlc)

    print("Playing audio:")
    adapter.play_audio("song.mp3")
    adapter.play_audio("video.vlc")

    print("\nPlaying video:")
    adapter.play_video("movie.mp4")
    adapter.play_video("film.vlc")

    # Using object adapter
    mp4 = Mp4Player()
    obj_adapter = MediaPlayerAdapter(mp4)

    print("\nObject Adapter:")
    obj_adapter.play_audio("track.mp3")
    obj_adapter.play_video("clip.mp4")


def demo_data_exporter():
    print("\n--- Data Exporter Adapter ---")

    data = [
        {"name": "Alice", "age": 30, "city": "NYC"},
        {"name": "Bob", "age": 25, "city": "LA"}
    ]

    exporters = [
        ("JSON", JsonExporter()),
        ("XML", XmlExporter()),
        ("CSV", CsvExporter())
    ]

    for name, exporter in exporters:
        adapter = DataExporterAdapter(exporter)
        result = adapter.export(data)
        print(f"\n{name} Export:")
        print(result[:200] + "..." if len(result) > 200 else result)


def demo_payment_adapter():
    print("\n--- Payment System Adapter ---")

    legacy = LegacyPaymentSystem()
    modern = PaymentAdapter(legacy)

    # Charge
    result = modern.charge(99.99, "USD", "tok_visa_1234")
    print(f"Charge result: {result}")

    # Refund
    result = modern.refund(result["transaction_id"], 50.00)
    print(f"Refund result: {result}")


def demo_database_adapter():
    print("\n--- Database Adapter ---")

    mysql = MySQLDatabase()
    pg = PostgreSQLDatabase()
    pg_adapter = PostgresAdapter(pg)

    print("MySQL:")
    mysql.query("SELECT * FROM users")
    mysql.execute("INSERT INTO users VALUES (2, 'Test')")

    print("\nPostgreSQL (via adapter):")
    pg_adapter.query("SELECT * FROM users")
    pg_adapter.execute("INSERT INTO users VALUES (2, 'Test')")


def demo_logger_adapter():
    print("\n--- Logger Adapter ---")

    third_party = ThirdPartyLogger()
    logger = LoggerAdapter(third_party)

    logger.debug("Debug message")
    logger.info("Info message")
    logger.warning("Warning message")
    logger.error("Error message")


def demo_adapter_patterns():
    print("\n--- Adapter Pattern Variants ---")

    print("1. Class Adapter: Uses multiple inheritance")
    print("2. Object Adapter: Uses composition (preferred)")
    print("3. Two-way Adapter: Implements both interfaces")
    print("4. Pluggable Adapter: Configurable at runtime")

    # Pluggable adapter example
    class PluggableAdapter(MediaPlayer):
        def __init__(self):
            self._players = {}

        def register(self, format: str, player: AdvancedMediaPlayer):
            self._players[format] = player

        def play_audio(self, filename: str):
            ext = filename.split('.')[-1].lower()
            if ext in self._players:
                self._players[ext].play_mp3(filename)
            else:
                print(f"No player for {ext}")

        def play_video(self, filename: str):
            ext = filename.split('.')[-1].lower()
            if ext in self._players:
                self._players[ext].play_mp4(filename)
            else:
                print(f"No player for {ext}")

    pluggable = PluggableAdapter()
    pluggable.register('mp3', VlcPlayer())
    pluggable.register('mp4', Mp4Player())

    pluggable.play_audio("song.mp3")
    pluggable.play_video("movie.mp4")


def main():
    print("=" * 60)
    print("ADAPTER PATTERN")
    print("=" * 60)

    demo_media_adapter()
    demo_data_exporter()
    demo_payment_adapter()
    demo_database_adapter()
    demo_logger_adapter()
    demo_adapter_patterns()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try adapter (or press Enter to skip):")
    try:
        third_party = ThirdPartyLogger()
        logger = LoggerAdapter(third_party)

        while True:
            print("\nCommands:")
            print("  log level message")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'log':
                level = cmd[1].lower()
                msg = ' '.join(cmd[2:])
                if level == 'debug':
                    logger.debug(msg)
                elif level == 'info':
                    logger.info(msg)
                elif level == 'warn':
                    logger.warning(msg)
                elif level == 'error':
                    logger.error(msg)
                else:
                    print("Levels: debug, info, warn, error")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()