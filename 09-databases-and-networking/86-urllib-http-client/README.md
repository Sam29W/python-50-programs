# urllib HTTP Client (localhost)

## 1. The problem

`urllib.request` is Python's built-in HTTP client library (no `pip install`
needed). It supports GET/POST requests, custom headers, query parameters, and
error handling via `URLError` and `HTTPError`. This program demonstrates all
of these against a tiny local HTTP server running on localhost in a background
thread — so the demo is fully self-contained and works offline.

## 2. What the program does

This program:

- Defines `run_server(stop_event)`: a tiny HTTP server on localhost that
  serves `/items?id=<id>` (GET, returns JSON), accepts POST to `/items`
  (returns 201 Created), and returns 404 for unknown paths.
- Demonstrates `urllib.request.urlopen` with:
  1. GET with query parameters (`urlencode`).
  2. GET with a custom `User-Agent` header (`Request(headers=...)`).
  3. POST with form data (`data=urlencode(...).encode()`).
  4. Error handling for a missing resource (`HTTPError` → code 404).
- `main()` starts the server in a background thread, runs all four demos,
  then shuts the server down cleanly.
- All networking is on localhost (`127.0.0.1`).

## 3. The approach, step by step

1. `run_server(stop_event)` — socket server on `127.0.0.1:18786`; parses the
   request line, extracts method/path/query; for GET `/items?id=X` returns a
   JSON item; for POST `/items` returns 201; otherwise 404.
2. Demo 1 — `urlopen("http://HOST:PORT/items?id=2")` with `urlencode`.
3. Demo 2 — `Request(url, headers={"User-Agent": "..."})` then `urlopen(req)`.
4. Demo 3 — `Request(url, data=urlencode(...).encode(), headers={...},
   method="POST")` then `urlopen(req)`.
5. Demo 4 — `urlopen(...)` for a missing id; catch `HTTPError` and print its
   `.code`.
6. `main()` — starts server thread, `time.sleep(0.3)`, runs demos 1-4, then
   `stop_event.set()` and `server_thread.join(timeout=5)` in `finally`.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
                if header_end != -1:
                    body = data[header_end + 4:]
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
```

## 5. Line-by-line explanation

- `import socket`, `threading`, `time` — run a local test server in a
  background thread.
- `from urllib.request import Request, urlopen` — `urlopen` fetches URLs;
  `Request` lets us set headers, data, and method.
- `from urllib.parse import urlencode` — encode a dict as a query string or
  form body.
- `from urllib.error import URLError, HTTPError` — catch client errors and
  HTTP status errors (4xx/5xx).
- `ITEMS` — in-memory "database" of id → name for the demo server.
- `run_server(...)` — minimal HTTP server: parses the first line, handles GET
  `/items?id=` and POST `/items`, returns JSON with proper `Content-Length`.
- Demo 1 — `urlencode({"id": "2"})` → `id=2`, appended to the URL as a query
  string.
- Demo 2 — `Request(url, headers={"User-Agent": ...})` sends a custom header.
- Demo 3 — `Request(..., data=..., method="POST")` sends form-encoded POST
  data with a `Content-Type` header.
- Demo 4 — `urlopen` raises `HTTPError` for 4xx/5xx; catch it and read
  `.code`.
- `main()` — orchestrates the server thread and all four demos, shutting down
  in `finally`.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/86-urllib-http-client/main.py
```

Sample run:

```
urllib HTTP Client (localhost)

1. GET /items?id=2 (query parameter)
   Status: 200
   Body: {"id": "2", "name": "banana"}

2. GET /items?id=3 with custom User-Agent header
   Status: 200
   Body: {"id": "3", "name": "cherry"}

3. POST /items with form data
   Status: 201
   Body: {"status": "created"}

4. GET /items?id=999 (missing resource)
   HTTPError: code 404

Server shut down.
```

Real output captured from the terminal:

- GET id=2 → `200`, body `{"id": "2", "name": "banana"}`
- GET id=3 with custom User-Agent → `200`, body `{"id": "3", "name": "cherry"}`
- POST form data → `201 Created`, body `{"status": "created"}`
- GET id=999 → `HTTPError: code 404` (caught, not a crash)

## 7. Key concepts learned

- `urlopen(url)` — simplest GET; returns a response object with `.status` and
  `.read()`.
- `Request(url, headers=..., data=..., method=...)` — full control over
  method, headers, and body.
- `urlencode(dict)` — percent-encode a dict for query strings or form bodies.
- `HTTPError` vs `URLError`: `HTTPError` for HTTP status errors (4xx/5xx);
  `URLError` for connection failures (DNS, refused, timeout).
- Reading a POST body on the server side: parse `Content-Length` header,
  read that many bytes from the socket.
- `Content-Length` header is required so the client knows the body length.

## 8. Complexity

- Time: O(1) per request (tiny responses).
- Space: O(1) per request; one connection at a time on the server.

## 9. Try it Yourself

Add a `DELETE /items?id=X` route handled by both server and client
(`Request(..., method="DELETE")`). Also add a `timeout` parameter to
`urlopen` and catch `URLError` when the server is down. Test both.