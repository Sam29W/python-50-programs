"""
HTTP Server from Scratch

Implementation of an HTTP/1.1 server from scratch using Python sockets,
supporting GET, POST, routing, static files, and middleware.
"""

import socket
import threading
import re
import os
import mimetypes
import json
import urllib.parse
from typing: Dict, List, Callable, Optional, Any, Tuple
from dataclasses import dataclass
from abc import ABC, abstractmethod
import time


@dataclass
class HTTPRequest:
    method: str
    path: str
    version: str
    headers: Dict[str, str]
    body: bytes
    query_params: Dict[str, str]
    path_params: Dict[str, str]


@dataclass
class HTTPResponse:
    status_code: int
    headers: Dict[str, str]
    body: bytes
    version: str = "HTTP/1.1"


class HTTPStatus:
    OK = 200
    CREATED = 201
    NO_CONTENT = 204
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    METHOD_NOT_ALLOWED = 405
    INTERNAL_SERVER_ERROR = 500
    NOT_IMPLEMENTED = 501

    MESSAGES = {
        200: "OK",
        201: "Created",
        204: "No Content",
        400: "Bad Request",
        401: "Unauthorized",
        403: "Forbidden",
        404: "Not Found",
        405: "Method Not Allowed",
        500: "Internal Server Error",
        501: "Not Implemented",
    }


class Router:
    """URL routing with parameter extraction."""

    def __init__(self):
        self.routes: Dict[str, Dict[str, Callable]] = {}
        self.static_routes: Dict[str, Callable] = {}

    def add_route(self, method: str, path: str, handler: Callable):
        """Add a route with dynamic parameters."""
        # Convert path pattern to regex
        pattern = path
        param_names = []

        # Replace {param} with regex capture groups
        def replace_param(match):
            param_names.append(match.group(1))
            return r'([^/]+)'

        pattern = re.sub(r'\{([^}]+)\}', replace_param, pattern)
        pattern = '^' + pattern + '$'

        if method not in self.routes:
            self.routes[method] = {}

        self.routes[method][pattern] = {
            'handler': handler,
            'params': param_names
        }

    def get(self, path: str, handler: Callable):
        self.add_route('GET', path, handler)

    def post(self, path: str, handler: Callable):
        self.add_route('POST', path, handler)

    def put(self, path: str, handler: Callable):
        self.add_route('PUT', path, handler)

    def delete(self, path: str, handler: Callable):
        self.add_route('DELETE', path, handler)

    def add_static_route(self, path: str, handler: Callable):
        self.static_routes[path] = handler

    def match(self, method: str, path: str) -> Tuple[Optional[Callable], Dict[str, str]]:
        """Match a request to a handler."""
        # Check static routes first
        if path in self.static_routes:
            return self.static_routes[path], {}

        # Check dynamic routes
        if method in self.routes:
            for pattern, route_info in self.routes[method].items():
                match = re.match(pattern, path)
                if match:
                    params = dict(zip(route_info['params'], match.groups()))
                    return route_info['handler'], params

        return None, {}


class Middleware:
    """Base middleware class."""

    def process_request(self, request: HTTPRequest) -> Optional[HTTPResponse]:
        return None

    def process_response(self, request: HTTPRequest, response: HTTPResponse) -> HTTPResponse:
        return response


class LoggingMiddleware(Middleware):
    def process_request(self, request: HTTPRequest) -> Optional[HTTPResponse]:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {request.method} {request.path}")
        return None

    def process_response(self, request: HTTPRequest, response: HTTPResponse) -> HTTPResponse:
        print(f"Response: {response.status_code}")
        return response


class CORSMiddleware(Middleware):
    def __init__(self, allowed_origins: List[str] = None, allowed_methods: List[str] = None):
        self.allowed_origins = allowed_origins or ['*']
        self.allowed_methods = allowed_methods or ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS']

    def process_request(self, request: HTTPRequest) -> Optional[HTTPResponse]:
        if request.method == 'OPTIONS':
            return HTTPResponse(
                status_code=204,
                headers={
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Methods': ', '.join(self.allowed_methods),
                    'Access-Control-Allow-Headers': 'Content-Type, Authorization',
                }
            )
        return None

    def process_response(self, request: HTTPRequest, response: HTTPResponse) -> HTTPResponse:
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = ', '.join(self.allowed_methods)
        return response


class AuthenticationMiddleware(Middleware):
    def __init__(self, valid_tokens: Set[str] = None):
        self.valid_tokens = valid_tokens or set()

    def process_request(self, request: HTTPRequest) -> Optional[HTTPResponse]:
        auth_header = request.headers.get('Authorization')
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header[7:]
            if token in self.valid_tokens:
                return None
        return HTTPResponse(
            status_code=401,
            headers={'WWW-Authenticate': 'Bearer'},
            body=b'Unauthorized'
        )


class RateLimitMiddleware(Middleware):
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(list)

    def process_request(self, request: HTTPRequest) -> Optional[HTTPResponse]:
        client_ip = request.headers.get('X-Forwarded-For', 'unknown')
        now = time.time()

        # Clean old requests
        self.requests[client_ip] = [
            t for t in self.requests[client_ip]
            if now - t < 60
        ]

        if len(self.requests[client_ip]) >= 100:
            return HTTPResponse(
                status_code=429,
                headers={'Retry-After': '60'},
                body=b'Rate limit exceeded'
            )

        self.requests[client_ip].append(now)
        return None


class HTTPServer:
    """HTTP/1.1 Server implementation."""

    def __init__(self, host: str = 'localhost', port: int = 8080):
        self.host = host
        self.port = port
        self.router = Router()
        self.middlewares: List[Middleware] = []
        self.static_dir = None
        self.server_socket = None
        self.running = False

    def add_middleware(self, middleware: Middleware):
        self.middlewares.append(middleware)

    def set_static_dir(self, directory: str):
        self.static_dir = directory
        # Add static file handler
        self.router.add_static_route('/static/', self._serve_static)

    def _serve_static(self, request: HTTPRequest) -> HTTPResponse:
        if not self.static_dir:
            return HTTPResponse(404, {}, b'Not Found')

        file_path = request.path[len('/static/'):]
        if not file_path:
            file_path = 'index.html'

        full_path = os.path.join(self.static_dir, file_path)

        if not os.path.exists(full_path) or not os.path.isfile(full_path):
            return HTTPResponse(404, {}, b'Not Found')

        # Security: prevent directory traversal
        full_path = os.path.normpath(full_path)
        if not full_path.startswith(os.path.abspath(self.static_dir)):
            return HTTPResponse(403, {}, b'Forbidden')

        with open(full_path, 'rb') as f:
            content = f.read()

        mime_type, _ = mimetypes.guess_type(full_path)
        return HTTPResponse(
            200,
            {'Content-Type': mime_type or 'application/octet-stream'},
            content
        )

    def parse_request(self, data: bytes) -> HTTPRequest:
        """Parse raw HTTP request."""
        text = data.decode('utf-8', errors='replace')
        lines = text.split('\r\n')

        if not lines:
            raise ValueError("Empty request")

        # Parse request line
        request_line = lines[0].split()
        if len(request_line) != 3:
            raise ValueError("Invalid request line")

        method, path, version = request_line

        # Parse headers
        headers = {}
        body_start = 0
        for i, line in enumerate(lines[1:], 1):
            if not line:
                body_start = i + 1
                break
            if ':' in line:
                key, value = line.split(':', 1)
                headers[key.strip()] = value.strip()

        # Parse body
        body = b''
        if body_start < len(lines):
            body = '\r\n'.join(lines[body_start:]).encode('utf-8')

        # Parse query parameters
        path = path.split('?')[0] if '?' in path else path
        query_string = path.split('?')[1] if '?' in path else ''
        query_params = urllib.parse.parse_qs(query_string, keep_blank_values=True)
        query_params = {k: v[0] if v else '' for k, v in query_params.items()}

        return HTTPRequest(
            method=method,
            path=path,
            version=version,
            headers=headers,
            body=body,
            query_params=query_params,
            path_params={}
        )

    def handle_request(self, request: HTTPRequest) -> HTTPResponse:
        """Process request through middleware and router."""
        # Process request middleware
        for middleware in self.middlewares:
            response = middleware.process_request(request)
            if response:
                return middleware.process_response(request, response)

        # Route request
        handler, path_params = self.router.match(request.method, request.path)
        request.path_params = path_params

        if not handler:
            return HTTPResponse(404, {}, b'Not Found')

        try:
            response = handler(request)
        except Exception as e:
            return HTTPResponse(500, {}, f'Internal Server Error: {str(e)}'.encode())

        # Process response middleware
        for middleware in reversed(self.middlewares):
            response = middleware.process_response(request, response)

        return response

    def build_response(self, response: HTTPResponse) -> bytes:
        """Build HTTP response bytes."""
        status_text = HTTPStatus.MESSAGES.get(response.status_code, 'Unknown')
        response_line = f"{response.version} {response.status_code} {status_text}\r\n"

        # Default headers
        headers = {
            'Server': 'Python-HTTP/1.0',
            'Date': time.strftime('%a, %d %b %Y %H:%M:%S GMT', time.gmtime()),
            'Content-Length': str(len(response.body)),
            'Connection': 'close',
        }
        headers.update(response.headers)

        header_lines = '\r\n'.join(f"{k}: {v}" for k, v in headers.items())
        response_bytes = (response_line + header_lines + '\r\n\r\n').encode() + response.body
        return response_bytes

    def handle_client(self, client_socket: socket.socket, address: Tuple[str, int]):
        """Handle a single client connection."""
        try:
            # Read request
            data = b''
            while True:
                chunk = client_socket.recv(4096)
                if not chunk:
                    break
                data += chunk
                if b'\r\n\r\n' in data:
                    # Check if we have full body
                    header_end = data.find(b'\r\n\r\n')
                    headers_text = data[:header_end].decode('utf-8', errors='replace')

                    # Check Content-Length
                    content_length = 0
                    for line in headers_text.split('\r\n'):
                        if line.lower().startswith('content-length:'):
                            content_length = int(line.split(':')[1].strip())
                            break

                    body_start = header_end + 4
                    body_length = len(data) - body_start

                    if body_length >= content_length:
                        break

            if not data:
                return

            # Parse request
            request = self.parse_request(data)

            # Handle request
            response = self.handle_request(request)

            # Send response
            client_socket.sendall(self.build_response(response))

        except Exception as e:
            print(f"Error handling client {address}: {e}")
        finally:
            client_socket.close()

    def start(self):
        """Start the server."""
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        self.running = True

        print(f"Server running on http://{self.host}:{self.port}")

        try:
            while self.running:
                client_socket, address = self.server_socket.accept()
                client_thread = threading.Thread(
                    target=self.handle_client,
                    args=(client_socket, address)
                )
                client_thread.daemon = True
                client_thread.start()
        except KeyboardInterrupt:
            print("\nShutting down...")
        finally:
            self.running = False
            if self.server_socket:
                self.server_socket.close()


# Convenience functions for handlers
def json_response(data: Any, status: int = 200) -> HTTPResponse:
    return HTTPResponse(
        status,
        {'Content-Type': 'application/json'},
        json.dumps(data).encode()
    )


def html_response(html: str, status: int = 200) -> HTTPResponse:
    return HTTPResponse(
        status,
        {'Content-Type': 'text/html; charset=utf-8'},
        html.encode('utf-8')
    )


def text_response(text: str, status: int = 200) -> HTTPResponse:
    return HTTPResponse(
        status,
        {'Content-Type': 'text/plain; charset=utf-8'},
        text.encode('utf-8')
    )


# Demo handlers
def demo_handlers(server: HTTPServer):
    """Register demo handlers."""

    @server.router.get('/')
    def index(request: HTTPRequest) -> HTTPResponse:
        return html_response("""
        <h1>Welcome to Python HTTP Server</h1>
        <p>Try these endpoints:</p>
        <ul>
            <li><a href="/api/users">GET /api/users</a></li>
            <li><a href="/api/users/1">GET /api/users/1</a></li>
            <li><a href="/echo">POST /echo</a></li>
            <li><a href="/static/index.html">Static file</a></li>
        </ul>
        """)

    @server.router.get('/api/users')
    def get_users(request: HTTPRequest) -> HTTPResponse:
        users = [
            {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
            {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'},
            {'id': 3, 'name': 'Charlie', 'email': 'charlie@example.com'},
        ]
        return json_response(users)

    @server.router.get('/api/users/{id}')
    def get_user(request: HTTPRequest) -> HTTPResponse:
        user_id = int(request.path_params.get('id', 0))
        users = {1: {'id': 1, 'name': 'Alice'}, 2: {'id': 2, 'name': 'Bob'}}
        if user_id in users:
            return json_response(users[user_id])
        return json_response({'error': 'User not found'}, 404)

    @server.router.post('/api/users')
    def create_user(request: HTTPRequest) -> HTTPResponse:
        try:
            data = json.loads(request.body.decode())
            user = {'id': 4, **data}
            return json_response(user, 201)
        except json.JSONDecodeError:
            return json_response({'error': 'Invalid JSON'}, 400)

    @server.router.post('/echo')
    def echo(request: HTTPRequest) -> HTTPResponse:
        return json_response({
            'method': request.method,
            'path': request.path,
            'headers': request.headers,
            'body': request.body.decode('utf-8', errors='replace'),
            'query': request.query_params,
        })

    @server.router.get('/headers')
    def show_headers(request: HTTPRequest) -> HTTPResponse:
        return json_response(dict(request.headers))

    @server.router.get('/query')
    def show_query(request: HTTPRequest) -> HTTPResponse:
        return json_response(request.query_params)


def demo_basic_server():
    print("--- Basic HTTP Server ---")

    server = HTTPServer('localhost', 8080)
    server.add_middleware(LoggingMiddleware())
    server.add_middleware(CORSMiddleware())
    demo_handlers(server)

    # Create static directory
    os.makedirs('static', exist_ok=True)
    with open('static/index.html', 'w') as f:
        f.write("<h1>Static File Served!</h1>")

    server.set_static_dir('static')

    print("Server would run on http://localhost:8080")
    print("Endpoints:")
    print("  GET  /")
    print("  GET  /api/users")
    print("  GET  /api/users/{id}")
    print("  POST /api/users")
    print("  POST /echo")
    print("  GET  /headers")
    print("  GET  /query")
    print("  GET  /static/")


def demo_middleware_chain():
    print("\n--- Middleware Chain ---")

    server = HTTPServer('localhost', 8081)

    # Add multiple middlewares
    server.add_middleware(LoggingMiddleware())
    server.add_middleware(CORSMiddleware())
    server.add_middleware(AuthenticationMiddleware({'valid-token-123'}))
    server.add_middleware(RateLimitMiddleware(max_requests=5, window_seconds=60))

    @server.router.get('/protected')
    def protected(request: HTTPRequest) -> HTTPResponse:
        return json_response({'message': 'Access granted!'})

    print("Middleware chain: Logging -> CORS -> Auth -> RateLimit")


def demo_request_parsing():
    print("\n--- Request Parsing ---")

    server = HTTPServer()

    # Test GET request
    get_request = b"""GET /api/users/123?name=test&active=true HTTP/1.1\r
Host: localhost:8080\r
User-Agent: Python/3.9\r
Accept: application/json\r
Authorization: Bearer token123\r
\r
"""

    req = server.parse_request(get_request)
    print(f"Method: {req.method}")
    print(f"Path: {req.path}")
    print(f"Query params: {req.query_params}")
    print(f"Path params: {req.path_params}")
    print(f"Headers: {req.headers}")
    print(f"Body: {req.body}")

    # Test POST request
    post_request = b"""POST /api/users HTTP/1.1\r
Host: localhost:8080\r
Content-Type: application/json\r
Content-Length: 42\r
\r
{"name": "Alice", "email": "alice@example.com"}"""

    req = server.parse_request(post_request)
    print(f"\nPOST Method: {req.method}")
    print(f"Path: {req.path}")
    print(f"Body: {req.body.decode()}")


def demo_routing():
    print("\n--- Dynamic Routing ---")

    router = Router()

    def user_handler(request):
        return f"User: {request.path_params.get('id')}"

    def post_handler(request):
        return f"Post: {request.path_params.get('post_id')}"

    router.get('/users/{id}', user_handler)
    router.get('/posts/{post_id}/comments/{comment_id}', post_handler)

    handler, params = router.match('GET', '/users/123')
    print(f"Matched: {handler}, params: {params}")

    handler, params = router.match('GET', '/posts/42/comments/7')
    print(f"Matched: {handler}, params: {params}")

    handler, params = router.match('GET', '/unknown')
    print(f"No match: {handler}")


def demo_response_building():
    print("\n--- Response Building ---")

    # JSON response
    resp = json_response({'message': 'Hello'}, 200)
    print(f"JSON response:\n{resp}")

    # HTML response
    resp = html_response("<h1>Hello</h1>", 200)
    print(f"HTML response:\n{resp}")

    # Error response
    resp = HTTPResponse(404, {'Content-Type': 'application/json'},
                       b'{"error": "Not found"}')
    print(f"Error response:\n{resp}")


def demo_multithreading():
    print("\n--- Multi-threaded Handling ---")

    server = HTTPServer('localhost', 8082)

    @server.router.get('/slow')
    def slow_endpoint(request: HTTPRequest) -> HTTPResponse:
        time.sleep(1)
        return json_response({'message': 'Slow response'})

    @server.router.get('/fast')
    def fast_endpoint(request: HTTPRequest) -> HTTPResponse:
        return json_response({'message': 'Fast response'})

    print("Server would handle concurrent requests on multiple threads")


def demo_file_upload():
    print("\n--- File Upload Handling ---")

    def parse_multipart(body: bytes, content_type: str) -> Dict:
        """Parse multipart/form-data."""
        if 'multipart/form-data' not in content_type:
            return {}

        boundary = content_type.split('boundary=')[1]
        parts = body.split(('--' + boundary).encode())

        files = {}
        for part in parts:
            if not part.strip() or part.strip() == b'--':
                continue

            header_end = part.find(b'\r\n\r\n')
            if header_end == -1:
                continue

            headers_text = part[:header_end].decode('utf-8', errors='replace')
            content = part[header_end + 4:-2]  # Remove \r\n\r\n and trailing \r\n

            headers = {}
            for line in headers_text.split('\r\n'):
                if ':' in line:
                    k, v = line.split(':', 1)
                    headers[k.strip()] = v.strip()

            if 'Content-Disposition' in headers:
                disp = headers['Content-Disposition']
                name_match = re.search(r'name="([^"]+)"', disp)
                filename_match = re.search(r'filename="([^"]+)"', disp)

                name = name_match.group(1) if name_match else 'file'
                filename = filename_match.group(1) if filename_match else 'upload'

                files[name] = {
                    'filename': filename,
                    'content': content,
                    'content_type': headers.get('Content-Type', 'application/octet-stream')
                }

        return files

    # Example multipart body
    boundary = "boundary123"
    body = (
        f'--{boundary}\r\n'
        'Content-Disposition: form-data; name="file"; filename="test.txt"\r\n'
        'Content-Type: text/plain\r\n\r\n'
        'Hello World\r\n'
        f'--{boundary}--\r\n'
    ).encode()

    content_type = f'multipart/form-data; boundary={boundary}'
    files = parse_multipart(body, content_type)
    print(f"Parsed files: {files}")


def main():
    print("=" * 60)
    print("HTTP SERVER FROM SCRATCH")
    print("=" * 60)

    demo_basic_server()
    demo_middleware_chain()
    demo_request_parsing()
    demo_routing()
    demo_response_building()
    demo_multithreading()
    demo_file_upload()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try HTTP server (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  start - start server (background)")
            print("  parse - parse request")
            print("  route - test routing")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'parse':
                demo_request_parsing()
            elif cmd == 'route':
                demo_routing()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()