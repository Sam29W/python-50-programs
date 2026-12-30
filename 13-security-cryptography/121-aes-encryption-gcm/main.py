"""
AES Encryption with GCM Mode

Advanced Encryption Standard (AES) in Galois/Counter Mode (GCM).
Provides authenticated encryption with associated data (AEAD).
"""

import os
from typing: Any, Optional, Tuple, Dict
from dataclasses import dataclass
import struct


@dataclass
class AESGCMResult:
    ciphertext: bytes
    tag: bytes
    nonce: bytes


class AESCipher:
    """AES GCM Cipher implementation."""

    def __init__(self, key: bytes):
        if len(key) not in [16, 24, 32]:
            raise ValueError("Key must be 16, 24, or 32 bytes")
        self.key = key

    def encrypt(self, plaintext: bytes, aad: bytes = b"") -> AESGCMResult:
        """Encrypt plaintext with AES-GCM."""
        # Generate random 96-bit nonce
        nonce = os.urandom(12)

        # Simplified AES-GCM - in production use cryptography library
        # This is a conceptual implementation
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        aesgcm = AESGCM(self.key)
        ciphertext = aesgcm.encrypt(nonce, plaintext, aad)

        # Split: first 12 bytes are nonce, rest is ciphertext+tag
        tag = ciphertext[-16:]
        ciphertext = ciphertext[:-16]

        return AESGCMResult(ciphertext=ciphertext, tag=tag, nonce=nonce)

    def decrypt(self, nonce: bytes, ciphertext: bytes, tag: bytes) -> bytes:
        """Decrypt ciphertext with AES-GCM."""
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        aesgcm = AESGCM(self.key)

        try:
            plaintext = aesgcm.decrypt(nonce, ciphertext + tag, b"")
            return plaintext
        except Exception as e:
            raise ValueError("Authentication failed - message may have been tampered with") from e


class AESCipherManual:
    """Manual AES GCM implementation (conceptual)."""

    def __init__(self, key: bytes):
        if len(key) not in [16, 24, 32]:
            raise ValueError("Key must be 16, 24, or 32 bytes")
        self.key = key

    def encrypt(self, plaintext: bytes, aad: bytes = b"") -> AESGCMResult:
        """Encrypt using AES-GCM (simplified conceptual)."""
        nonce = os.urandom(12)

        # Real AES-GCM involves:
        # 1. GHASH computation
        # 2. Counter mode encryption
        # 3. Authentication tag generation
        # This is a simplified placeholder

        # For production use, always use: from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        raise NotImplementedError("Use cryptography library for production AES-GCM")

    def decrypt(self, nonce: bytes, ciphertext: bytes, tag: bytes) -> bytes:
        """Decrypt ciphertext (conceptual)."""
        raise NotImplementedError("Use cryptography library for production AES-GCM")


def aes_encrypt(key: bytes, plaintext: bytes, aad: bytes = b"") -> Tuple[bytes, bytes, bytes]:
    """Convenience function for AES-GCM encryption."""
    cipher = AESCipher(key)
    result = cipher.encrypt(plaintext, aad)
    return result.ciphertext, result.tag, result.nonce


def aes_decrypt(key: bytes, nonce: bytes, ciphertext: bytes, tag: bytes) -> bytes:
    """Convenience function for AES-GCM decryption."""
    cipher = AESCipher(key)
    return cipher.decrypt(nonce, ciphertext, tag)


def demo_aes_gcm():
    print("--- AES-GCM Encryption ---")

    # Generate 256-bit key
    key = os.urandom(32)

    plaintext = b"Secret message for AES-GCM encryption test"

    # Encrypt
    ciphertext, tag, nonce = aes_encrypt(key, plaintext)
    print(f"Plaintext: {plaintext}")
    print(f"Ciphertext (hex): {ciphertext.hex()}")
    print(f"Tag (hex): {tag.hex()}")
    print(f"Nonce (hex): {nonce.hex()}")

    # Decrypt
    decrypted = aes_decrypt(key, nonce, ciphertext, tag)
    print(f"Decrypted: {decrypted}")
    print(f"Match: {decrypted == plaintext}")


def demo_aes_manual():
    print("\n--- Manual AES Conceptual ---")

    print("AES-GCM Real Implementation:")
    print("""
    AES-GCM (Galois/Counter Mode) provides:
    1. Confidentiality via AES block cipher in counter mode
    2. Authenticity via Galois Message Authentication Code (GMAC)
    3. Associated Data (AAD) integrity
    4. Nonce (IV): 96-bit random value
    5. Authentication Tag: 128-bit tag appended to ciphertext

    Real implementation requires:
    - GHASH polynomial evaluation over GF(2^128)
    - Counter mode block cipher operations
    - Proper nonce uniqueness (never reuse nonce with same key)
    """)

    # For production, always use:
    # from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    # aesgcm = AESGCM(key)
    # ciphertext = aesgcm.encrypt(nonce, data, aad)


def main():
    print("=" * 60)
    print("AES ENCRYPTION WITH GCM")
    print("=" * 60)

    demo_aes_gcm()
    demo_aes_manual()

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()