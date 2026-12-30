"""urllib HTTP client.

A self-contained HTTP client using urllib.request (standard library). It
starts a tiny local HTTP server on localhost in a background thread, then
demonstrates: GET with query parameters, custom headers, POST with form data,
and error handling for a missing resource. All networking is on localhost.
"""

import socket
import threading
import time
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import URLError, HTTPError

HOST = "127.0.0.1"
PORT = 18786

# Simple in-memory "API"
ITEMS = {"1": "apple", "2": "banana", "3": "cherry"}


def run_server(stop_event):
    """Run a tiny HTTP server on localhost until stop_event is set."""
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

            try:
                text = data.decode("utf-8", errors="replace")
            except Exception:
                text = ""
            first_line = text.split("\r\n")[0] if text else ""
            parts = first_line.split()

            method = parts[0] if len(parts) > 0 else ""
            path = parts[1] if len(parts) > 1 else ""

            # Parse query string
            if "?" in path:
                path, query = path.split("?", 1)
            else:
                query = ""

            # Read body for POST
            body = b""
            if method == "POST":
                headers = {}
                header_end = text.find("\r\n\r\n")
                header_block = text[: header_end if header_end != -1 else len(text)]
                for line in header_block.split("\r\n")[1:]:
                    if ": " in line:
                        k, v = line.split(": ", 1)
                        headers[k] = v
                length = int(headers.get("Content-Length", "0"))
                # The first recv may already contain the body after \r\n\r\n
                if header_end != -1:
                    body = data[header_end + 4 :]
                conn.settimeout(2)
                try:
                    while len(body) < length:
                        chunk = conn.recv(length - len(body))
                        if not chunk:
                            break
                        body += chunk
                except socket.timeout:
                    pass

            # Build response
            if method == "GET" and path == "/items":
                item_id = None
                for pair in query.split("&"):
                    if pair.startswith("id="):
                        item_id = pair.split("=", 1)[1]
                if item_id and item_id in ITEMS:
                    payload = f'{{"id": "{item_id}", "name": "{ITEMS[item_id]}"}}'.encode()
                    resp = (
                        "HTTP/1.1 200 OK\r\n"
                        "Content-Type: application/json\r\n"
                        f"Content-Length: {len(payload)}\r\n"
                        "Connection: close\r\n\r\n"
                    ).encode() + payload
                else:
                    payload = b'{"error": "not found"}'
                    resp = (
                        "HTTP/1.1 404 Not Found\r\n"
                        "Content-Type: application/json\r\n"
                        f"Content-Length: {len(payload)}\r\n"
                        "Connection: close\r\n\r\n"
                    ).encode() + payload
            elif method == "POST" and path == "/items":
                payload = b'{"status": "created"}'
                resp = (
                    "HTTP/1.1 201 Created\r\n"
                    "Content-Type: application/json\r\n"
                    f"Content-Length: {len(payload)}\r\n"
                    "Connection: close\r\n\r\n"
                ).encode() + payload
            else:
                payload = b'{"error": "not found"}'
                resp = (
                    "HTTP/1.1 404 Not Found\r\n"
                    "Content-Type: application/json\r\n"
                    f"Content-Length: {len(payload)}\r\n"
                    "Connection: close\r\n\r\n"
                ).encode() + payload

            try:
                conn.sendall(resp)
            except OSError:
                pass

    server.close()


def main():
    """Run the urllib HTTP client demo."""
    print("urllib HTTP Client (localhost)")

    stop_event = threading.Event()
    server_thread = threading.Thread(target=run_server, args=(stop_event,))
    server_thread.start()
    time.sleep(0.3)

    try:
        # 1. GET with query parameters
        print("\n1. GET /items?id=2 (query parameter)")
        url = "http://{}:{}/items?{}".format(HOST, PORT, urlencode({"id": "2"}))
        with urlopen(url, timeout=3) as resp:
            print(f"   Status: {resp.status}")
            print(f"   Body: {resp.read().decode()}")

        # 2. GET with custom headers
        print("\n2. GET /items?id=3 with custom User-Agent header")
        url = "http://{}:{}/items?{}".format(HOST, PORT, urlencode({"id": "3"}))
        req = Request(url, headers={"User-Agent": "maruti-rag-client/1.0"})
        with urlopen(req, timeout=3) as resp:
            print(f"   Status: {resp.status}")
            print(f"   Body: {resp.read().decode()}")

        # 3. POST with form data
        print("\n3. POST /items with form data")
        data = urlencode({"name": "dragonfruit"}).encode()
        req = Request(
            "http://{}:{}/items".format(HOST, PORT),
            data=data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        with urlopen(req, timeout=3) as resp:
            print(f"   Status: {resp.status}")
            print(f"   Body: {resp.read().decode()}")

        # 4. Error handling for missing resource
        print("\n4. GET /items?id=999 (missing resource)")
        url = "http://{}:{}/items?{}".format(HOST, PORT, urlencode({"id": "999"}))
        try:
            with urlopen(url, timeout=3) as resp:
                print(f"   Status: {resp.status}")
        except HTTPError as exc:
            print(f"   HTTPError: code {exc.code}")
        except URLError as exc:
            print(f"   URLError: {exc}")

    finally:
        stop_event.set()
        server_thread.join(timeout=5)
        print("\nServer shut down.")


if __name__ == "__main__":
    main()