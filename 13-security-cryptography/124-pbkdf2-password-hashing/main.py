"""
PBKDF2 Password Hashing

Password-Based Key Derivation Function 2 (PBKDF2) with HMAC-SHA256.
Provides key stretching for secure password hashing.
"""

import hashlib
import time
import os
from typing: Any, Optional, List, Tuple
from dataclasses import dataclass


@dataclass
class PBKDF2Result:
    hash: str
    salt: str
    iterations: int
    digest_module: str


class PBKDF2:
    """PBKDF2 password hashing implementation."""

    def __init__(self, password: str, salt: str = None, iterations: int = 100000,
                 hash_module: str = "sha256"):
        self.password = password
        self.salt = salt or os.urandom(16).hex()
        self.iterations = iterations
        self.hash_module = hash_module

    def hash(self) -> PBKDF2Result:
        """Compute PBKDF2 hash."""
        dk = hashlib.pbkdf2_hmac(
            self.hash_module,
            self.password.encode('utf-8'),
            self.salt.encode('utf-8'),
            self.iterations
        )

        return PBKDF2Result(
            hash=dk.hex(),
            salt=self.salt,
            iterations=self.iterations,
            digest_module=self.hash_module
        )

    @staticmethod
    def validate(hash_hex: str, salt: str, password: str, iterations: int = 100000,
                 hash_module: str = "sha256") -> bool:
        """Validate a password against stored hash."""
        generated = PBKDF2(password, salt, iterations, hash_module).hash()
        return generated.hash == hash_hex


def demo_pbkdf2():
    print("--- PBKDF2 Password Hashing ---")

    password = "MySecurePassword123!"

    # Hash password
    hasher = PBKDF2(password, iterations=100000)
    result = hasher.hash()

    print(f"Password: {password}")
    print(f"Hash: {result.hash[:32]}...")
    print(f"Salt: {result.salt}")
    print(f"Iterations: {result.iterations}")
    print(f"Digest module: {result.digest_module}")

    # Verify password
    print(f"\nVerify password:")
    print(f"  Correct password: {PBKDF2.validate(result.hash, result.salt, password)}")
    print(f"  Wrong password: {PBKDF2.validate(result.hash, result.salt, 'WrongPassword')}")


def demo_comparison():
    print("\n--- PBKDF2 vs Scrypt vs Argon2 ---")

    print("PBKDF2 parameters:")
    print("  -iterations: controls work factor")
    print("  -salt: prevents rainbow tables")
    print("  -hash_module: SHA-256, SHA-512")

    print("\nComparison with Argon2 (newer):")
    print("  -memory_cost: controls memory usage")
    print("  -time_cost: controls time factor")
    print("  -parallelism: controls degree of parallelism")
    print("  -threads: number of CPU threads")

    print("\nRecommendation:")
    print("  - For legacy systems: PBKDF2 is widely supported")
    print("  - For new systems: Argon2 is the winner (PWD competition)")
    print("  - PBKDF2 is still acceptable with sufficient iterations (≥100k)")


def main():
    print("=" * 60)
    print("PBKDF2 PASSWORD HASHING")
    print("=" * 60)

    demo_pbkdf2()
    demo_comparison()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try PBKDF2 (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  hash password - hash a password")
            print("  verify hash salt password - verify password")
            print("  x - exit")
            cmd = input("> ").strip()

            if not cmd: continue
            if cmd[0] == 'hash':
                password = cmd[1] if len(cmd) > 1 else "MySecurePassword123!"
                hasher = PBKDF2(password, iterations=100000)
                result = hasher.hash()
                print(f"Hash: {result.hash[:32]}...")
                print(f"Salt: {result.salt}")
            elif cmd[0] == 'verify':
                hash_str = cmd[1] if len(cmd) > 1 else result.hash
                salt = cmd[2] if len(cmd) > 2 else result.salt
                password = cmd[3] if len(cmd) > 3 else "MySecurePassword123!"
                print(f"Valid: {PBKDF2.validate(hash_str, salt, password)}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()