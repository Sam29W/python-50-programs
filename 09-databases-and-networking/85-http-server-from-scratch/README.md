# HTTP Server from Scratch (localhost)

## 1. The problem

HTTP is the protocol of the web. While Python has `http.server` in the
standard library, understanding what happens beneath — parsing raw HTTP
request lines, building responses with status codes and headers — is valuable.
This program builds a minimal HTTP/1.1 server directly on the `socket` module
(using `urllib.request.urlopen` only as the client), running on localhost.

## 2. What the program does

This program:

- Defines `ROUTES`: a dict mapping URL paths to `(status, content_type, body)`
  tuples for `/`, `/about`, and `/time`.
- Defines `build_response(status, content_type, body)`: builds an HTTP/1.1
  response bytes object with status line, headers (`Content-Type`,
  `Content-Length`, `Connection: close`), blank line, and body.
- Defines `handle_request(request_bytes)`: parses the first line of the
  request, extracts method and path, returns a 200 response for known routes,
  404 for unknown paths, 400 for malformed requests, 405 for non-GET methods.
- Defines `run_server(stop_event)`: binds a TCP server socket on localhost,
  accepts one connection at a time, reads the request, sends the response,
  runs until `stop_event` is set.
- `main()` starts the server in a background thread, fetches `/`, `/about`,
  `/time`, and `/nonexistent` via `urllib.request.urlopen`, prints responses,
  then shuts the server down cleanly.

## 3. The approach, step by step

1. `build_response(status, content_type, body)` — encode body to UTF-8 bytes,
   build headers string with `Content-Length: <len>`, encode headers, concat
   headers + body.
2. `handle_request(request_bytes)` — decode, split on `\r\n`, take the first
   line, split on whitespace to get method and path; route lookup or error.
3. `run_server(stop_event)` — `socket(AF_INET, SOCK_STREAM)`, `SO_REUSEADDR`,
   `bind`, `listen(1)`, `settimeout(0.5)`, accept loop, `recv(4096)`,
   `handle_request`, `sendall(response)`.
4. `main()` — start server thread, `time.sleep(0.3)`, `urlopen` each path,
   print status/body, `stop_event.set()`, `server_thread.join(timeout=5)`.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import socket` — low-level TCP networking.
- `import threading` — run the server in a background thread.
- `import time` — `time.sleep(0.3)` to let the server bind before fetching.
- `from urllib.request import urlopen` — client to fetch pages from our own
  server (used only in `main()`, not in the server itself).
- `from urllib.error import URLError` — catch 404/connection errors from the
  client side.
- `ROUTES` — hardcoded path → (status, content_type, body) mapping.
- `build_response(...)` — assembles HTTP/1.1 response: status line, headers
  (`Content-Type`, `Content-Length`, `Connection: close`), blank line, body.
- `handle_request(...)` — parses `METHOD /path HTTP/1.1` from the first line;
  returns 200/404/405/400 as appropriate.
- `run_server(...)` — accept loop with 0.5s timeout (to poll `stop_event`),
  `recv(4096)`, `handle_request`, `sendall`.
- `fetch(path)` — `urlopen` from our local server; returns decoded body.
- `main()` — starts server, fetches 4 paths (3 valid + 1 nonexistent → 404),
  prints responses, shuts down server in `finally`.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/85-http-server-from-scratch/main.py
```

Sample run:

```
HTTP Server from Scratch (localhost)

GET /
  Response (55 chars): '<h1>Home</h1><p>Welcome to the minimal HTTP server.</p>'

GET /about
  Response (58 chars): '<h1>About</h1><p>A from-scratch HTTP server in Python.</p>'

GET /time
  Response (37 chars): '<h1>Time</h1><p>Server time page.</p>'

GET /nonexistent
  Error: HTTP Error 404: Not Found

Server shut down.
```

Real output captured from the terminal:

- `GET /` → 200 with HTML body
- `GET /about` → 200 with HTML body
- `GET /time` → 200 with HTML body
- `GET /nonexistent` → `urllib.error.HTTPError: 404 Not Found` (caught and
  printed)

## 7. Key concepts learned

- HTTP/1.1 request format: `METHOD /path HTTP/1.1` on the first line,
  headers separated by `\r\n`, blank line ends headers.
- HTTP response format: status line, headers (`Content-Length` required for
  `Connection: close`), blank line, body.
- `Content-Length`: tells the client how many body bytes to read.
- Building a server on raw `socket`: `bind`/`listen`/`accept`/`recv`/`sendall`.
- `urllib.request.urlopen` as an HTTP client to test the server.
- `SO_REUSEADDR` for quick port rebinding.

## 8. Complexity

- Time: O(1) per request (fixed routes, small body).
- Space: O(1) per connection; one connection handled at a time.

## 9. Try it Yourself

Add a `/headers` route that echoes back the request headers as HTML. Also add
a simple `/form` route that reads POST body data. Test both (you'll need to
parse POST bodies and headers in `handle_request`).