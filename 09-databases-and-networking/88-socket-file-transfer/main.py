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