"""HTTP server from scratch.

A minimal HTTP/1.1 server built directly on the `socket` module (no
http.server framework). It runs on localhost, handles GET requests for a few
hardcoded paths, returns basic HTML responses with status codes and headers,
and shuts down cleanly after the demo.
"""

import socket
import threading
import time
from urllib.request import urlopen
from urllib.error import URLError

HOST = "127.0.0.1"
PORT = 18785

# Route -> (status, content_type, body)
ROUTES = {
    "/": ("200 OK", "text/html", "<h1>Home</h1><p>Welcome to the minimal HTTP server.</p>"),
    "/about": ("200 OK", "text/html", "<h1>About</h1><p>A from-scratch HTTP server in Python.</p>"),
    "/time": ("200 OK", "text/html", "<h1>Time</h1><p>Server time page.</p>"),
}


def build_response(status, content_type, body):
    """Build an HTTP/1.1 response as bytes."""
    body_bytes = body.encode("utf-8")
    headers = (
        f"HTTP/1.1 {status}\r\n"
        f"Content-Type: {content_type}; charset=utf-8\r\n"
        f"Content-Length: {len(body_bytes)}\r\n"
        f"Connection: close\r\n"
        f"\r\n"
    )
    return headers.encode("utf-8") + body_bytes


def handle_request(request_bytes):
    """Parse an HTTP request line and return a response bytes object."""
    try:
        first_line = request_bytes.decode("utf-8", errors="replace").split("\r\n")[0]
        parts = first_line.split()
        if len(parts) < 2:
            return build_response("400 Bad Request", "text/plain", "Bad request")
        method, path = parts[0], parts[1]
    except Exception:
        return build_response("400 Bad Request", "text/plain", "Bad request")

    if method != "GET":
        return build_response("405 Method Not Allowed", "text/plain", "Method not allowed")

    if path in ROUTES:
        status, content_type, body = ROUTES[path]
        return build_response(status, content_type, body)

    return build_response("404 Not Found", "text/plain", "Not found")


def run_server(stop_event):
    """Run the minimal HTTP server until stop_event is set."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    server.settimeout(0.5)

    while not stop_event.is_set():
        try:
            conn, _ = server.accept()
        except socket.timeout:
            continue
        except OSError:
            break

        with conn:
            conn.settimeout(1)
            try:
                data = conn.recv(4096)
            except socket.timeout:
                continue
            except OSError:
                continue
            if not data:
                continue
            response = handle_request(data)
            try:
                conn.sendall(response)
            except OSError:
                pass

    server.close()


def fetch(path):
    """Fetch `path` from the local server and return the decoded body."""
    with urlopen(f"http://{HOST}:{PORT}{path}", timeout=3) as resp:
        return resp.read().decode("utf-8")


def main():
    """Run the HTTP server from scratch demo."""
    print("HTTP Server from Scratch (localhost)")

    stop_event = threading.Event()
    server_thread = threading.Thread(target=run_server, args=(stop_event,))
    server_thread.start()
    time.sleep(0.3)

    try:
        paths = ["/", "/about", "/time", "/nonexistent"]
        for path in paths:
            print(f"\nGET {path}")
            try:
                body = fetch(path)
                print(f"  Response ({len(body)} chars): {body[:80]!r}")
            except URLError as exc:
                print(f"  Error: {exc}")
    finally:
        stop_event.set()
        server_thread.join(timeout=5)
        print("\nServer shut down.")


if __name__ == "__main__":
    main()