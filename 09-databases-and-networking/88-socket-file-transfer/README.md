# Socket File Transfer (localhost)

## 1. The problem

Transferring a file over a network requires sending the file's size first
(so the receiver knows how many bytes to expect), then the raw bytes, and
finally verifying the received file matches the original. This program shows
a TCP file transfer on localhost using the `socket` module, with MD5
checksums for integrity verification.

## 2. What the program does

This program:

- Defines `compute_md5(path)`: returns the MD5 hex digest of a file.
- Defines `make_sample_file(path, size)`: writes a deterministic sample file
  of `size` bytes.
- Defines `receiver(stop_event, result)`: listens on `127.0.0.1:18788`,
  accepts one connection, reads an 8-byte size header, then reads exactly
  that many bytes, writes them to a temp file, verifies MD5, and stores the
  result in a shared dict.
- Defines `sender(file_path)`: connects to the receiver, sends an 8-byte
  size header, sends the file bytes in 64 KB chunks, waits for an "OK"
  confirmation.
- `main()` creates a sample file, starts the receiver in a background thread,
  sends the file, compares MD5 hashes, then cleans up temp files.
- All networking is on localhost (`127.0.0.1`).

## 3. The approach, step by step

1. `compute_md5(path)` — read the file in 64 KB chunks, update an
   `hashlib.md5()` object, return the hex digest.
2. `make_sample_file(path, size)` — write `bytes((i % 256) for i in range(size))`.
3. `receiver(stop_event, result)` — bind/listen on the port; accept one
   connection; read exactly 8 bytes for the size header (`int.from_bytes`);
   read exactly `file_size` bytes; write to `received_file.bin`; compute MD5;
   store status, path, md5, size in `result`; send `b"OK"` confirmation.
4. `sender(file_path)` — `getsize` for the header; `sendall` the 8-byte size;
   `sendall` file bytes in chunks; `recv(1024)` for confirmation; return
   whether response is `b"OK"`.
5. `main()` — create sample file, compute its MD5, start receiver thread,
   `time.sleep(0.3)`, `sender(src_path)`, join receiver thread, compare MD5s,
   clean up temp files.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Socket file transfer.

Transfers a file from a sender to a receiver over TCP on localhost using the
socket module (standard library). The receiver listens on a port, accepts one
connection, reads the file size then the file bytes, writes them to disk, and
verifies the content matches the original. The sender connects, sends the
size header and file bytes, and waits for confirmation.
"""

import hashlib
import os
import socket
import threading
import tempfile
import time

HOST = "127.0.0.1"
PORT = 18788


def compute_md5(path):
    """Return the MD5 hex digest of a file."""
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def make_sample_file(path, size=2048):
    """Write a deterministic sample file of `size` bytes."""
    data = bytes((i % 256) for i in range(size))
    with open(path, "wb") as f:
        f.write(data)


def receiver(stop_event, result):
    """Listen for one connection, receive the file, write it, verify MD5."""
    result["status"] = "waiting"
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    server.settimeout(0.5)

    conn = None
    try:
        while not stop_event.is_set():
            try:
                conn, _ = server.accept()
                break
            except socket.timeout:
                continue
        if conn is None:
            result["status"] = "no connection"
            return

        with conn:
            conn.settimeout(5)
            # Read 8-byte size header
            size_data = b""
            while len(size_data) < 8:
                chunk = conn.recv(8 - len(size_data))
                if not chunk:
                    result["status"] = "connection closed"
                    return
                size_data += chunk
            file_size = int.from_bytes(size_data, "big")

            # Read file bytes
            received = b""
            while len(received) < file_size:
                chunk = conn.recv(min(65536, file_size - len(received)))
                if not chunk:
                    result["status"] = "incomplete transfer"
                    return
                received += chunk

            # Write to output file
            out_path = os.path.join(tempfile.gettempdir(), "received_file.bin")
            with open(out_path, "wb") as f:
                f.write(received)

            result["received_path"] = out_path
            result["received_md5"] = hashlib.md5(received).hexdigest()
            result["file_size"] = file_size
            result["status"] = "ok"

            # Send confirmation
            conn.sendall(b"OK")
    finally:
        server.close()


def sender(file_path):
    """Connect to the receiver and send the file."""
    file_size = os.path.getsize(file_path)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(5)
        s.connect((HOST, PORT))
        # Send 8-byte size header
        s.sendall(file_size.to_bytes(8, "big"))
        # Send file bytes
        with open(file_path, "rb") as f:
            while True:
                chunk = f.read(65536)
                if not chunk:
                    break
                s.sendall(chunk)
        # Wait for confirmation
        resp = s.recv(1024)
        return resp == b"OK"


def main():
    """Run the socket file transfer demo."""
    print("Socket File Transfer (localhost)")

    # Create a sample file
    src_path = os.path.join(tempfile.gettempdir(), "send_file.bin")
    make_sample_file(src_path, 2048)
    src_md5 = compute_md5(src_path)
    print(f"  Source file: {src_path} ({os.path.getsize(src_path)} bytes)")
    print(f"  Source MD5:  {src_md5}")

    result = {}
    stop_event = threading.Event()
    receiver_thread = threading.Thread(target=receiver, args=(stop_event, result))
    receiver_thread.start()

    # Give receiver time to start listening
    time.sleep(0.3)

    try:
        print("\nSending file...")
        ok = sender(src_path)
        print(f"  Sender confirmation: {ok}")

        receiver_thread.join(timeout=10)
        stop_event.set()

        print(f"\nTransfer status: {result.get('status')}")
        if result.get("status") == "ok":
            print(f"  Received file: {result.get('received_path')}")
            print(f"  Received size:   {result.get('file_size')} bytes")
            print(f"  Received MD5:    {result.get('received_md5')}")
            print(f"  Source MD5:      {src_md5}")
            print(f"  Match: {result.get('received_md5') == src_md5}")
    finally:
        stop_event.set()
        receiver_thread.join(timeout=5)

    # Cleanup
    for p in (src_path, result.get("received_path")):
        if p and os.path.exists(p):
            try:
                os.remove(p)
            except OSError:
                pass

    print("\nFile transfer demo complete.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import hashlib` — for MD5 checksums (`hashlib.md5()`).
- `import os` — `os.path.getsize`, `os.path.exists`, `os.remove`, `os.path.join`.
- `import socket` — TCP networking.
- `import threading` — run the receiver in a background thread.
- `import tempfile` — `tempfile.gettempdir()` for sample/received file paths.
- `import time` — `time.sleep(0.3)` to let the receiver start listening.
- `compute_md5(path)` — reads in 64 KB chunks via `iter(lambda: f.read(65536), b"")`.
- `make_sample_file(path, size)` — deterministic bytes so the test is repeatable.
- `receiver(...)` — reads an 8-byte big-endian size header, then reads exactly
  `file_size` bytes (looping `recv` until complete), writes the file, computes
  MD5, stores results, sends `b"OK"`.
- `sender(file_path)` — sends `file_size.to_bytes(8, "big")`, then file bytes
  in 64 KB chunks, then waits for `b"OK"`.
- `main()` — coordinates the transfer, compares source vs received MD5,
  cleans up temp files in a `finally`-like block.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/88-socket-file-transfer/main.py
```

Sample run (paths vary by system):

```
Socket File Transfer (localhost)
  Source file: /tmp/send_file.bin (2048 bytes)
  Source MD5:  1576a94d6cb334dd126cb1c27f19e0f2

Sending file...
  Sender confirmation: True

Transfer status: ok
  Received file: /tmp/received_file.bin
  Received size:   2048 bytes
  Received MD5:    1576a94d6cb334dd126cb1c27f19e0f2
  Source MD5:      1576a94d6cb334dd126cb1c27f19e0f2
  Match: True

File transfer demo complete.
```

Real output captured from the terminal:

- Source file created (2048 bytes) with MD5 computed.
- Sender confirmation: `True` (receiver sent `b"OK"`).
- Transfer status: `ok`.
- Received MD5 matches source MD5 → `Match: True`.
- Temp files cleaned up afterward.

## 7. Key concepts learned

- Length-prefixed framing: send the 8-byte size first so the receiver knows
  exactly how many bytes to read (TCP is a byte stream, not message-based).
- `int.from_bytes(size_data, "big")` / `file_size.to_bytes(8, "big")`:
  convert between integers and fixed-width byte sequences.
- `sendall`: sends all bytes (retransmits internally if needed) — simpler than
  checking `send` return values.
- MD5 verification: compare hashes to confirm the file wasn't corrupted in
  transit.
- `tempfile.gettempdir()`: system temp directory for scratch files.

## 8. Complexity

- Time: O(file_size) to read, send, write, and hash the file.
- Space: O(chunk_size) = O(64 KB) for the transfer buffer; O(file_size) for
  the received bytes before writing.

## 9. Try it Yourself

Add a progress indicator (print bytes transferred so far). Also add support
for resuming an interrupted transfer (send from a given offset). Test both.