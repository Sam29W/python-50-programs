"""
RSA Digital Signature Implementation

RSA (Rivest-Shamir-Adleman) digital signature scheme.
Provides message authentication, non-repudiation, and integrity.
"""

import math
import random
from typing: Any, Optional, Tuple, List
from dataclasses: dataclass, field


def mod_exp(base: int, exponent: int, modulus: int) -> int:
    """Modular exponentiation using fast squaring."""
    result = 1
    base = base % modulus
    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        exponent = exponent >> 1
        base = (base * base) % modulus
    return result


def generate_large_prime(bits: int = 512) -> int:
    """Generate a large prime number (simplified for demonstration)."""
    # In production, use sympy or cryptography library
    # This is a conceptual implementation
    while True:
        num = random.getrandbits(bits)
        if num % 2 == 0:
            num += 1
        # Simple primality test (Miller-Rabin would be better)
        is_prime = True
        for i in range(3, int(math.isqrt(num)) + 1, 2):
            if num % i == 0:
                is_prime = False
                break
        if is_prime and num > 1:
            return num


@dataclass
class RSAKeyPair:
    """RSA key pair (public and private)."""
    public_key: Tuple[int, int]  # (e, n)
    private_key: Tuple[int, int]  # (d, n)
    modulus: int  # n = p * q


def generate_rsa_keys(keysize: int = 2048) -> RSAKeyPair:
    """Generate RSA key pair."""
    # Generate two large primes
    p = generate_large_prime(keysize // 4)
    q = generate_large_prime(keysize // 4)

    n = p * q  # Modulus
    phi = (p - 1) * (q - 1)  # Euler's totient

    # Public exponent e
    e = 65537  # Common choice: 2^16 + 1

    # Private exponent d: d * e ≡ 1 (mod phi)
    d = pow(e, -1, phi)

    return RSAKeyPair(
        public_key=(e, n),
        private_key=(d, n),
        modulus=n
    )


def rsa_encrypt(message: int, public_key: Tuple[int, int]) -> int:
    """RSA encryption: c = m^e mod n."""
    e, n = public_key
    return mod_exp(message, e, n)


def rsa_decrypt(ciphertext: int, private_key: Tuple[int, int]) -> int:
    """RSA decryption: m = c^d mod n."""
    d, n = private_key
    return mod_exp(ciphertext, d, n)


def rsa_sign(message_hash: int, private_key: Tuple[int, int]) -> int:
    """RSA signature: s = m^d mod n."""
    d, n = private_key
    return mod_exp(message_hash, d, n)


def rsa_verify(signature: int, public_key: Tuple[int, int], message_hash: int) -> bool:
    """RSA signature verification: m = s^e mod n."""
    e, n = public_key
    recovered_hash = mod_exp(signature, e, n)
    return recovered_hash == message_hash


# Example usage
def demo_rsa_signature():
    print("--- RSA Digital Signature ---")

    # Generate keys
    key_pair = generate_rsa_keys(1024)

    # Message
    message = "This is a confidential document"
    message_hash = hash(message.encode()) % (key_pair.modulus - 1)

    # Sign
    signature = rsa_sign(message_hash, key_pair.private_key)

    # Verify
    is_valid = rsa_verify(signature, key_pair.public_key, message_hash)

    print(f"Original message hash: {message_hash}")
    print(f"Signature valid: {is_valid}")

    if is_valid:
        print("✓ Signature verified successfully")
    else:
        print("✗ Signature verification failed")


def demo_rsa_encryption():
    print("\n--- RSA Encryption ---")

    # Generate keys
    key_pair = generate_rsa_keys(1024)

    # Message
    message = "Secret data"
    message_int = int.from_bytes(message.encode(), 'big') % key_pair.modulus

    # Encrypt
    ciphertext = rsa_encrypt(message_int, key_pair.public_key)

    # Decrypt
    decrypted = rsa_decrypt(ciphertext, key_pair.private_key)

    # Decode
    decrypted_message = decrypted.to_bytes((decrypted.bit_length() + 7) // 8, 'big').decode()

    print(f"Original: {message}")
    print(f"Decrypted: {decrypted_message}")
    print(f"Match: {decrypted_message == message}")


def main():
    print("=" * 60)
    print("RSA DIGITAL SIGNATURE")
    print("=" * 60)

    demo_rsa_signature()
    demo_rsa_encryption()

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()