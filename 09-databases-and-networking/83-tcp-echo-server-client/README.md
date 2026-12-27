# TCP Echo Server and Client (localhost)

## 1. The problem

TCP (Transmission Control Protocol) is a reliable, connection-oriented
network protocol. An echo server receives data from a client and sends it
back unchanged — the simplest useful network service. This program shows a
client and server communicating over TCP on localhost using Python's
`socket` module, with the server running in a background thread.

## 2. What the program does

This program:

- Defines `start_echo_server(stop_event, received)`: binds a TCP server
  socket to `127.0.0.1:18765`, accepts one client connection, reads lines,
  echoes them back, and appends received text to a shared list. Runs until
  `stop_event` is set.
- Defines `run_client(messages)`: connects to the server, sends each message
  followed by a newline, reads the echoed line, returns all responses.
- `main()` starts the server in a `threading.Thread`, sends 3 messages from
  the client, prints sent/received pairs, then shuts the server down cleanly
  via `stop_event`.
- Uses `SO_REUSEADDR` so the port can be reused immediately after shutdown.
- All networking is on localhost (`127.0.0.1`).

## 3. The approach, step by step

1. `start_echo_server(stop_event, received)`:
   - Create `socket.socket(AF_INET, SOCK_STREAM)`, set `SO_REUSEADDR`.
   - `bind((HOST, PORT))`, `listen(1)`, set a 0.5s timeout so the loop can
     check `stop_event` between accepts.
   - Loop until `stop_event.is_set()`: `accept()` a connection, then loop
     `recv(1024)`; on data, decode, append to `received`, `sendall` the echo
     plus newline; break when client closes (`not data`).
   - Close the server socket when done.
2. `run_client(messages)`:
   - Create a socket, `connect((HOST, PORT))`, set a 3s timeout.
   - For each message: `sendall(msg + "\n")`, then read bytes until a
     newline, decode, strip, append to responses.
   - Return responses.
3. `main()`:
   - Create `threading.Event()` and a `received = []` list.
   - Start the server thread, `time.sleep(0.3)` to let it listen.
   - `try/finally`: run the client, print results, then `stop_event.set()`
     and `server_thread.join(timeout=5)`.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import socket` — low-level networking interface.
- `import threading` — run the server in a background thread so the main
  thread can act as the client.
- `import time` — `time.sleep(0.3)` to let the server start listening before
  the client connects.
- `HOST = "127.0.0.1"` — localhost only; the server is not reachable from
  other machines.
- `PORT = 18765` — an arbitrary non-privileged port (>1024).
- `start_echo_server(...)` — `SO_REUSEADDR` lets us rebind the port right
  after closing; `settimeout(0.5)` lets the accept loop poll `stop_event`.
- `conn.recv(1024)` — reads up to 1024 bytes; returns `b""` when the client
  closes the connection.
- `conn.sendall((text + "\n").encode("utf-8"))` — echoes the text back with a
  newline delimiter so the client can read line by line.
- `run_client(...)` — reads until `b"\n"` to delimit messages (TCP is a byte
  stream, not message-based).
- `main()` — `try/finally` guarantees `stop_event.set()` runs even if the
  client errors, so the server thread always shuts down.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/83-tcp-echo-server-client/main.py
```

Sample run:

```
TCP Echo Server and Client (localhost)

Client sending 3 message(s)...
Client received echoes:
  sent: 'Hello'  ->  received: 'Hello'
  sent: 'TCP echo works'  ->  received: 'TCP echo works'
  sent: 'Goodbye'  ->  received: 'Goodbye'

Server received: ['Hello', 'TCP echo works', 'Goodbye']

Server shut down.
```

Real output captured from the terminal:

- Client sends "Hello" → receives "Hello" (echo)
- Client sends "TCP echo works" → receives "TCP echo works"
- Client sends "Goodbye" → receives "Goodbye"
- Server's `received` list → `['Hello', 'TCP echo works', 'Goodbye']`
- Server shut down cleanly via `stop_event`

## 7. Key concepts learned

- TCP socket: `socket(AF_INET, SOCK_STREAM)` for reliable stream connections.
- `bind`/`listen`/`accept` on the server; `connect` on the client.
- `SO_REUSEADDR`: allows rebinding a port shortly after closing (avoids
  "address already in use" errors).
- TCP is a byte stream: use a delimiter (newline) to separate messages.
- `threading.Thread` + `threading.Event`: run the server concurrently and
  signal shutdown cleanly.
- `conn.settimeout`: avoid blocking forever on `recv`/`accept`.

## 8. Complexity

- Time: O(messages) — each message is sent and echoed once.
- Space: O(messages) for the `received` list and response buffer.

## 9. Try it Yourself

Add a second client connecting simultaneously (the server currently handles
one at a time — observe what happens). Also add a `try/except
ConnectionRefusedError` in the client to handle a missing server gracefully.
Test both.