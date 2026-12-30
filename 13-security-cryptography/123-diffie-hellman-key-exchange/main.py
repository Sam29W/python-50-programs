"""
Diffie-Hellman Key Exchange

Implementation of the Diffie-Hellman key exchange protocol.
Two parties can establish a shared secret over an insecure channel.
"""

import random
from typing: Any, Optional, Tuple
from dataclasses: dataclass, field


class DiffieHellman:
    """Diffie-Hellman key exchange implementation."""

    def __init__(self, key_size: int = 2048):
        self.key_size = key_size
        self.p = 0  # Large prime
        self.g = 0  # Generator
        self.private_key = 0
        self.public_key = 0
        self.shared_secret = 0

    def _generate_parameters(self):
        """Generate DH parameters (p, g)."""
        # In practice, use standardized parameters (RFC 3526, etc.)
        # Conceptual: generate large prime p and generator g
        self.p = self._generate_large_prime()
        self.g = 2  # Common generator for many primes

    def _generate_large_prime(self) -> int:
        """Generate a large prime number (simplified)."""
        # In practice, use sympy or cryptography library
        import sympy
        return sympy.next_prime(random.getrandbits(1024))

    def generate_keys(self):
        """Generate public/private key pair."""
        self._generate_parameters()
        self.private_key = random.randint(2, self.p - 2)
        self.public_key = pow(self.g, self.private_key, self.p)

    def compute_shared_secret(self, other_public_key: int):
        """Compute shared secret: s = other_public_key^private_key mod p."""
        self.shared_secret = pow(other_public_key, self.private_key, self.p)


def demo_diffie_hellman():
    print("--- Diffie-Hellman Key Exchange ---")

    # Alice and Bob
    alice = DiffieHellman()
    bob = DiffieHellman()

    # Generate keys
    alice.generate_keys()
    bob.generate_keys()

    print(f"Alice's public key: {alice.public_key}")
    print(f"Bob's public key: {bob.public_key}")

    # Exchange public keys (over insecure channel)
    # Alice computes shared secret
    alice.compute_shared_secret(bob.public_key)
    # Bob computes shared secret
    bob.compute_shared_secret(alice.public_key)

    print(f"Alice's shared secret: {alice.shared_secret}")
    print(f"Bob's shared secret: {bob.shared_secret}")

    # Verify they match
    if alice.shared_secret == bob.shared_secret:
        print("\n✓ Shared secrets match! Secure communication can begin.")
    else:
        print("✗ Shared secrets do NOT match!")


def main():
    print("=" * 60)
    print("DIFFIE-HELLMAN KEY EXCHANGE")
    print("=" * 60)

    demo_diffie_hellman()

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()