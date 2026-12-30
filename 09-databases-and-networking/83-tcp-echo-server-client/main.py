"""TCP echo server and client.

A single program that runs a TCP echo server on localhost in a background
thread, then connects a client to it, sends several messages, receives the
echoes back, and shuts both down cleanly. All networking is on localhost
(127.0.0.1) using the socket module (standard library).
"""

import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 18765  # arbitrary non-privileged port


def start_echo_server(stop_event, received):
    """Run a TCP echo server until stop_event is set.

    Accepts one client connection, reads lines, echoes them back, and stops
    when the client disconnects or stop_event is set.
    """
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    server.settimeout(0.5)

    while not stop_event.is_set():
        try:
            conn, addr = server.accept()
        except socket.timeout:
            continue
        except OSError:
            break

        with conn:
            conn.settimeout(0.5)
            while not stop_event.is_set():
                try:
                    data = conn.recv(1024)
                except socket.timeout:
                    continue
                except OSError:
                    break
                if not data:
                    break  # client closed
                text = data.decode("utf-8").strip()
                received.append(text)
                conn.sendall((text + "\n").encode("utf-8"))

    server.close()


def run_client(messages):
    """Connect to the echo server, send messages, return echoed responses."""
    responses = []
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        s.connect((HOST, PORT))
        for msg in messages:
            s.sendall((msg + "\n").encode("utf-8"))
            # Read the echo line
            line = b""
            while not line.endswith(b"\n"):
                chunk = s.recv(1024)
                if not chunk:
                    break
                line += chunk
            responses.append(line.decode("utf-8").strip())
    return responses


def main():
    """Run the TCP echo server/client demo."""
    print("TCP Echo Server and Client (localhost)")

    messages = ["Hello", "TCP echo works", "Goodbye"]
    stop_event = threading.Event()
    received = []

    # Start server in a background thread
    server_thread = threading.Thread(target=start_echo_server, args=(stop_event, received))
    server_thread.start()

    # Give the server a moment to start listening
    time.sleep(0.3)

    try:
        print(f"\nClient sending {len(messages)} message(s)...")
        responses = run_client(messages)
        print("Client received echoes:")
        for msg, resp in zip(messages, responses):
            print(f"  sent: {msg!r}  ->  received: {resp!r}")

        print(f"\nServer received: {received}")
    finally:
        # Shut down the server cleanly
        stop_event.set()
        server_thread.join(timeout=5)
        print("\nServer shut down.")


if __name__ == "__main__":
    main()