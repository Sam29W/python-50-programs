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