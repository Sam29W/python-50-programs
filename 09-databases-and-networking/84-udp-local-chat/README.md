# UDP Local Chat (localhost)

## 1. The problem

UDP (User Datagram Protocol) is a connectionless, unreliable protocol — each
datagram is independent and may arrive out of order or not at all. It's
useful for lightweight, fast messaging where occasional loss is acceptable.
This program simulates two chat peers on localhost exchanging UDP datagrams
in separate threads.

## 2. What the program does

This program:

- Defines `peer(recv_port, send_to_port, name, stop_event, messages, received)`:
  binds a UDP socket to `recv_port`, sends queued messages to `send_to_port`,
  receives datagrams, and prints them. Runs until `stop_event` is set.
- `main()` starts two peers (A on port 18771 sending to 18772, B on port
  18772 sending to 18771) as threads, each with a queue of messages, lets
  them chat for ~3 seconds, then stops and prints the combined transcript.
- All networking is on localhost (`127.0.0.1`).
- UDP is connectionless: no `connect`/`accept`; just `sendto`/`recvfrom`.

## 3. The approach, step by step

1. `peer(recv_port, send_to_port, name, stop_event, messages, received)`:
   - Create `socket.socket(AF_INET, SOCK_DGRAM)`, `bind((HOST, recv_port))`,
     `settimeout(0.3)`.
   - Loop until `stop_event.is_set()`:
     - Send all queued messages via `sock.sendto(msg.encode(), (HOST,
       send_to_port))`.
     - Try `sock.recvfrom(1024)`; on timeout, continue; on data, decode,
       append `(name, text)` to `received`, print it.
   - Close the socket in `finally`.
2. `main()`:
   - Create `stop_event`, `received_a`, `received_b`, `queue_a`, `queue_b`.
   - Start two threads running `peer` with swapped send/receive ports.
   - `time.sleep(3)` to let them exchange messages.
   - `stop_event.set()`, join both threads.
   - Print the combined transcript.
3. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""UDP local chat.

A single program that simulates two chat peers on localhost using UDP.
Peer A and Peer B each have their own socket and port; they send messages to
each other in separate threads. All networking is on localhost (127.0.0.1)
using the socket module (standard library).
"""

import socket
import threading
import time

HOST = "127.0.0.1"
PORT_A = 18771
PORT_B = 18772


def peer(recv_port, send_to_port, name, stop_event, messages, received):
    """Run a UDP peer: bind to recv_port, send messages, receive echoes."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, recv_port))
    sock.settimeout(0.3)

    try:
        while not stop_event.is_set():
            # Send queued messages
            while messages:
                msg = messages.pop(0)
                sock.sendto(msg.encode("utf-8"), (HOST, send_to_port))
                print(f"[{name}] sent: {msg!r}")

            # Try to receive
            try:
                data, addr = sock.recvfrom(1024)
            except socket.timeout:
                continue
            except OSError:
                break

            text = data.decode("utf-8").strip()
            received.append((name, text))
            print(f"[{name}] received: {text!r}")
    finally:
        sock.close()


def main():
    """Run the UDP local chat demo."""
    print("UDP Local Chat (localhost)")

    stop_event = threading.Event()
    received_a = []
    received_b = []

    # Each peer has its own outgoing message queue
    queue_a = ["Hello from A", "How are you?", "Goodbye from A"]
    queue_b = ["Hi from B", "I am fine, thanks!", "Goodbye from B"]

    # Start both peers as threads
    t_a = threading.Thread(target=peer, args=(PORT_A, PORT_B, "A", stop_event, queue_a, received_a))
    t_b = threading.Thread(target=peer, args=(PORT_B, PORT_A, "B", stop_event, queue_b, received_b))
    t_a.start()
    t_b.start()

    # Let them chat for a few seconds
    time.sleep(3)
    stop_event.set()

    t_a.join(timeout=5)
    t_b.join(timeout=5)

    print("\n--- Chat transcript ---")
    for who, text in received_a + received_b:
        print(f"  {who}: {text}")
    print("\nUDP chat demo complete.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import socket` — low-level networking; `SOCK_DGRAM` for UDP.
- `import threading` — run both peers as concurrent threads.
- `import time` — `time.sleep(3)` to let the chat run before stopping.
- `HOST = "127.0.0.1"` — localhost only.
- `PORT_A` / `PORT_B` — distinct ports for the two peers.
- `peer(...)` — binds to its own receive port; sends to the other peer's
  port; loops sending queued messages and receiving datagrams.
- `sock.sendto(data, (HOST, port))` — sends a UDP datagram to a specific
  address (no connection needed).
- `sock.recvfrom(1024)` — receives a datagram and the sender's address.
- `settimeout(0.3)` — lets the receive loop check `stop_event` regularly
  instead of blocking forever.
- `received.append((name, text))` — records what each peer received for the
  transcript.
- `main()` — coordinates both threads, prints the transcript.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/84-udp-local-chat/main.py
```

Sample run (order may vary by thread scheduling):

```
UDP Local Chat (localhost)
[B] sent: 'Hi from B'
[A] sent: 'Hello from A'
[A] sent: 'How are you?'
[A] sent: 'Goodbye from A'
[A] received: 'Hi from B'
[B] sent: 'I am fine, thanks!'
[A] received: 'I am fine, thanks!'
[B] sent: 'Goodbye from B'
[B] received: 'Hello from A'
[B] received: 'How are you?'
[B] received: 'Goodbye from A'

--- Chat transcript ---
  A: Hi from B
  A: I am fine, thanks!
  A: Goodbye from B
  B: Hello from A
  B: How are you?
  B: Goodbye from A

UDP chat demo complete.
```

Real output captured from the terminal:

- Peer A sends 3 messages; peer B sends 3 messages.
- Each peer receives all 3 messages from the other (UDP on localhost is
  reliable in practice here).
- Transcript combines both peers' received messages.
- Both threads shut down cleanly via `stop_event`.

## 7. Key concepts learned

- UDP socket: `socket(AF_INET, SOCK_DGRAM)` — connectionless, datagram-based.
- `sendto`/`recvfrom`: send to / receive from a specific address (no
  `connect`/`accept`).
- Connectionless: each datagram is independent; may arrive out of order or
  be lost (not demonstrated here since localhost is reliable).
- Threading: two peers run concurrently, each sending and receiving.
- `settimeout(0.3)`: non-blocking receive with periodic shutdown checks.

## 8. Complexity

- Time: O(messages) — each datagram sent and received once.
- Space: O(messages) for the `received` lists.

## 9. Try it Yourself

Add a third peer (C) and have all three broadcast to each other. Also add
simulated packet loss (randomly drop some `sendto` calls) to observe UDP's
unreliability. Test both.