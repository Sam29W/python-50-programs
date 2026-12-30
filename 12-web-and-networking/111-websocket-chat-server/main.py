"""
WebSocket Chat Server from Scratch

Implementation of a WebSocket server from scratch using Python sockets,
supporting real-time bidirectional communication, rooms, and message broadcasting.
"""

import socket
import threading
import hashlib
import base64
import struct
import json
import time
from typing: Dict, List, Set, Optional, Callable, Any
from dataclasses import dataclass, field
from collections import defaultdict
import urllib.parse


@dataclass
class WebSocketFrame:
    fin: bool
    opcode: int
    payload: bytes
    masked: bool = False
    masking_key: bytes = b''


@dataclass
class Client:
    socket: socket.socket
    address: tuple
    username: str = None
    rooms: Set[str] = field(default_factory=set)
    connected_at: float = field(default_factory=time.time)


class WebSocketServer:
    """WebSocket server implementation from scratch."""

    # WebSocket opcodes
    OPCODE_CONTINUATION = 0x0
    OPCODE_TEXT = 0x1
    OPCODE_BINARY = 0x2
    OPCODE_CLOSE = 0x8
    OPCODE_PING = 0x9
    OPCODE_PONG = 0xA

    # WebSocket GUID for handshake
    WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"

    def __init__(self, host: str = 'localhost', port: int = 8080):
        self.host = host
        self.port = port
        self.server_socket = None
        self.clients: Dict[socket.socket, 'Client'] = {}
        self.rooms: Dict[str, Set[socket.socket]] = defaultdict(set)
        self.running = False
        self.server_socket = None
        self.lock = threading.Lock()

    def _generate_accept_key(self, key: str) -> str:
        """Generate WebSocket accept key for handshake."""
        combined = key + self.WS_GUID
        sha1 = hashlib.sha1(combined.encode()).digest()
        return base64.b64encode(sha1).decode()

    def _parse_handshake(self, request: bytes) -> Dict[str, str]:
        """Parse HTTP upgrade request headers."""
        text = request.decode('utf-8', errors='replace')
        lines = text.split('\r\n')

        headers = {}
        for line in lines[1:]:
            if not line:
                break
            if ':' in line:
                key, value = line.split(':', 1)
                headers[key.strip().lower()] = value.strip()

        return headers

    def _create_handshake_response(self, headers: Dict[str, str]) -> bytes:
        """Create WebSocket handshake response."""
        ws_key = headers.get('sec-websocket-key', '')
        accept_key = self._generate_accept_key(ws_key)

        response = (
            "HTTP/1.1 101 Switching Protocols\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Accept: {accept_key}\r\n"
            "\r\n"
        )
        return response.encode()

    def _parse_frame(self, data: bytes) -> Optional[WebSocketFrame]:
        """Parse a WebSocket frame."""
        if len(data) < 2:
            return None

        byte1, byte2 = data[0], data[1]
        fin = (byte1 & 0x80) != 0
        opcode = byte1 & 0x0F
        masked = (byte2 & 0x80) != 0
        payload_len = byte2 & 0x7F

        offset = 2

        if payload_len == 126:
            if len(data) < 4:
                return None
            payload_len = struct.unpack('>H', data[2:4])[0]
            offset = 4
        elif payload_len == 127:
            if len(data) < 10:
                return None
            payload_len = struct.unpack('>Q', data[2:10])[0]
            offset = 10

        masking_key = b''
        if masked:
            if len(data) < offset + 4:
                return None
            masking_key = data[offset:offset+4]
            offset += 4

        if len(data) < offset + payload_len:
            return None

        payload = data[offset:offset+payload_len]

        if masked:
            payload = bytes(b ^ masking_key[i % 4] for i, b in enumerate(payload))

        return WebSocketFrame(
            fin=(data[0] & 0x80) != 0,
            opcode=data[0] & 0x0F,
            payload=payload,
            masked=masked,
            masking_key=masking_key
        )

    def _create_frame(self, payload: bytes, opcode: int = 0x1, fin: bool = True) -> bytes:
        """Create a WebSocket frame."""
        payload_len = len(payload)

        byte1 = 0x80 if fin else 0
        byte1 |= opcode

        if payload_len < 126:
            byte2 = payload_len
            header = struct.pack('BB', byte1, byte2)
        elif payload_len < 65536:
            byte2 = 126
            header = struct.pack('BBH', byte1, byte2, payload_len)
        else:
            byte2 = 127
            header = struct.pack('BBQ', byte1, byte2, payload_len)

        return header + payload

    def _send_frame(self, client_socket: socket.socket, payload: bytes,
                    opcode: int = 0x1, fin: bool = True):
        """Send a WebSocket frame to client."""
        frame = self._create_frame(payload, opcode)
        try:
            client_socket.sendall(frame)
        except Exception as e:
            print(f"Error sending frame: {e}")
            raise

    def _broadcast(self, room: str, message: str, exclude: socket.socket = None):
        """Broadcast message to all clients in a room."""
        if room not in self.rooms:
            return

        frame = self._create_frame(message.encode(), 0x1)

        with self.lock:
            clients = self.rooms[room].copy()

        for client_socket in clients:
            if client_socket != room:  # This logic needs fixing
                try:
                    client_socket.sendall(self._create_frame(message.encode(), 0x1))
                except:
                    pass

    def _handle_websocket(self, client_socket: socket.socket, address: tuple):
        """Handle WebSocket connection for a client."""
        buffer = b''

        # Read HTTP handshake
        while True:
            data = client_socket.recv(4096)
            if not data:
                return

            # Find end of HTTP headers
            if b'\r\n\r\n' in buffer:
                header_end = buffer.find(b'\r\n\r\n')
                headers_data = buffer[:header_end]
                body_start = header_end + 4

                # Parse handshake
                headers = self._parse_handshake(headers_data)

                # Check for WebSocket upgrade
                if headers.get('upgrade', '').lower() != 'websocket':
                    client_socket.sendall(b'HTTP/1.1 400 Bad Request\r\n\r\n')
                    return

                # Send handshake response
                accept_key = self._generate_accept_key(
                    headers.get('sec-websocket-key', '')
                )
                response = (
                    "HTTP/1.1 101 Switching Protocols\r\n"
                    "Upgrade: websocket\r\n"
                    "Connection: Upgrade\r\n"
                    f"Sec-WebSocket-Accept: {self._generate_accept_key(headers.get('sec-websocket-key', ''))}\r\n"
                    "\r\n"
                )
                client_socket.sendall(response.encode())

                # Initialize client
                client = Client(socket=client_socket, address=address)
                with self.lock:
                    self.clients[client_socket] = client

                print(f"Client connected: {address}")

                # Process WebSocket frames
                remaining = buffer[body_start:]
                self._process_frames(client_socket, remaining)
                return

            buffer += data

    def _process_frames(self, client_socket: socket.socket, buffer: bytes):
        """Process incoming WebSocket frames."""
        while True:
            if len(buffer) < 2:
                # Need more data
                data = client_socket.recv(4096)
                if not data:
                    break
                buffer += data
                continue

            frame = self._parse_frame(buffer)
            if not frame:
                # Need more data
                data = client_socket.recv(4096)
                if not data:
                    break
                buffer += data
                continue

            # Process frame
            frame_size = 2
            if (buffer[1] & 0x7F) == 126:
                frame_size = 4
            elif (buffer[1] & 0x7F) == 127:
                frame_size = 10

            if (buffer[1] & 0x80):
                frame_size += 4

            frame_size += frame.payload_len

            if len(buffer) < frame_size:
                data = client_socket.recv(4096)
                if not data:
                    break
                buffer += data
                continue

            # Process frame
            self._handle_frame(client_socket, frame)

            # Remove processed frame from buffer
            buffer = buffer[frame_size:]

            # Check for close frame
            if frame.opcode == 0x8:
                break

        # Cleanup
        self._disconnect_client(client_socket)

    def _handle_frame(self, client_socket: socket.socket, frame: WebSocketFrame):
        """Handle a WebSocket frame."""
        if frame.opcode == 0x8:  # Close
            self._send_frame(client_socket, b'', 0x8)
            raise ConnectionClosed()

        elif frame.opcode == 0x9:  # Ping
            self._send_frame(client_socket, frame.payload, 0xA)  # Pong

        elif frame.opcode == 0xA:  # Pong
            pass  # Ignore pong

        elif frame.opcode == 0x1:  # Text
            try:
                message = frame.payload.decode('utf-8')
                self._handle_message(client_socket, message)
            except UnicodeDecodeError:
                pass

        elif frame.opcode == 0x2:  # Binary
            pass  # Handle binary data if needed

    def _handle_message(self, client_socket: socket.socket, message: str):
        """Handle incoming message."""
        try:
            data = json.loads(message)
            msg_type = data.get('type', '')

            if msg_type == 'join':
                username = data.get('username', f'User-{id(client_socket)}')
                room = data.get('room', 'general')
                self._join_room(client_socket, username, room)

            elif msg_type == 'leave':
                room = data.get('room', 'general')
                self._leave_room(client_socket, room)

            elif msg_type == 'message':
                room = data.get('room', 'general')
                content = data.get('content', '')
                username = self.clients.get(client_socket, Client(None, None)).username
                self._broadcast_to_room(room, {
                    'type': 'message',
                    'username': username,
                    'content': content,
                    'timestamp': time.time()
                }, client_socket)

            elif msg_type == 'whisper':
                target = data.get('target', '')
                content = data.get('content', '')
                self._whisper(client_socket, target, content)

            elif msg_type == 'rooms':
                self._send_room_list(client_socket)

            elif msg_type == 'users':
                room = data.get('room', 'general')
                self._send_user_list(client_socket, room)

        except json.JSONDecodeError:
            pass

    def _join_room(self, client_socket: socket.socket, username: str, room: str):
        """Add client to a room."""
        with self.lock:
            if client_socket not in self.clients:
                self.clients[client_socket] = Client(socket=client_socket, address=('0.0.0.0', 0))

            client = self.clients[client_socket]
            client.username = username

            # Leave current rooms
            for r in client.rooms:
                if client_socket in self.rooms[r]:
                    self.rooms[r].discard(client_socket)

            # Join new room
            client.rooms.add(room)
            self.rooms[room].add(client_socket)

        # Notify room
        self._broadcast_to_room(room, {
            'type': 'system',
            'message': f'{username} joined the room',
            'timestamp': time.time()
        })

        # Send room info to client
        self._send(client_socket, {
            'type': 'joined',
            'room': room,
            'username': username
        })

    def _leave_room(self, client_socket: socket.socket, room: str):
        with self.lock:
            if client_socket in self.clients:
                client = self.clients[client_socket]
                if room in client.rooms:
                    client.rooms.discard(room)

                if client_socket in self.rooms[room]:
                    self.rooms[room].discard(client_socket)

        self._broadcast_to_room(room, {
            'type': 'system',
            'message': f'{self.clients.get(client_socket, Client(None, None)).username} left the room',
            'timestamp': time.time()
        })

    def _broadcast_to_room(self, room: str, message: dict, exclude: socket.socket = None):
        if room not in self.rooms:
            return

        message_json = json.dumps(message).encode()

        with self.lock:
            clients = list(self.rooms[room])

        for client_socket in clients:
            if client_socket is not None:
                try:
                    client_socket.sendall(self._create_frame(json.dumps(message).encode(), 0x1))
                except:
                    pass

    def _whisper(self, from_socket: socket.socket, target: str, content: str):
        """Send private message to user."""
        with self.lock:
            for sock, client in self.clients.items():
                if client.username == target:
                    self._send(sock, {
                        'type': 'whisper',
                        'from': self.clients.get(from_socket, Client(None, None)).username,
                        'content': content,
                        'timestamp': time.time()
                    })
                    return

    def _send_room_list(self, client_socket: socket.socket):
        with self.lock:
            rooms = list(self.rooms.keys())

        self._send(client_socket, {
            'type': 'rooms',
            'rooms': rooms
        })

    def _send_user_list(self, client_socket: socket.socket, room: str):
        with self.lock:
            users = []
            if room in self.rooms:
                for sock in self.rooms[room]:
                    if sock in self.clients:
                        users.append(self.clients[sock].username)

        self._send(client_socket, {
            'type': 'users',
            'room': room,
            'users': users
        })

    def _send(self, client_socket: socket.socket, message: dict):
        try:
            client_socket.sendall(self._create_frame(json.dumps(message).encode(), 0x1))
        except:
            pass

    def _disconnect_client(self, client_socket: socket.socket):
        with self.lock:
            if client_socket in self.clients:
                client = self.clients[client_socket]
                username = client.username

                # Remove from all rooms
                for room in client.rooms:
                    self.rooms[room].discard(client_socket)
                    self._broadcast_to_room(room, {
                        'type': 'system',
                        'message': f'{username} disconnected',
                        'timestamp': time.time()
                    })

                del self.clients[client_socket]

    def _send(self, client_socket: socket.socket, message: dict):
        try:
            frame = self._create_frame(json.dumps(message).encode(), 0x1)
            client_socket.sendall(frame)
        except:
            pass

    def start(self, host: str = 'localhost', port: int = 8080):
        """Start the WebSocket server."""
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind(('localhost', port))
        self.server_socket.listen(5)

        print(f"WebSocket server running on ws://localhost:{port}")

        try:
            while True:
                client_socket, address = self.server_socket.accept()
                client_thread = threading.Thread(
                    target=self._handle_websocket,
                    args=(client_socket, address)
                )
                client_thread.daemon = True
                client_thread.start()
        except KeyboardInterrupt:
            print("\nShutting down...")
        finally:
            for sock in self.clients:
                sock.close()
            if self.server_socket:
                self.server_socket.close()


class WebSocketClient:
    """Simple WebSocket client for testing."""

    def __init__(self, url: str):
        self.url = url
        self.socket = None
        self.connected = False

    def connect(self):
        """Connect to WebSocket server."""
        parsed = urllib.parse.urlparse(self.url)
        host = parsed.hostname or 'localhost'
        port = parsed.port or 8080

        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((host, port))

        # Send handshake
        key = base64.b64encode(os.urandom(16)).decode()
        request = (
            f"GET {parsed.path or '/'} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n"
            "\r\n"
        )
        self.socket.sendall(request.encode())

        # Read response
        response = self.socket.recv(4096).decode()
        if '101 Switching Protocols' in response:
            self.connected = True
            print("Connected to WebSocket server")
            return True
        return False

    def send(self, message: dict):
        """Send JSON message."""
        if not self.connected:
            return False

        frame = self._create_frame(json.dumps(message).encode())
        self.socket.sendall(frame)
        return True

    def receive(self) -> Optional[dict]:
        """Receive and parse a message."""
        buffer = b''
        while True:
            data = self.socket.recv(4096)
            if not data:
                return None

            buffer += data

            if len(buffer) < 2:
                continue

            byte1, byte2 = buffer[0], buffer[1]
            fin = (byte1 & 0x80) != 0
            opcode = byte1 & 0x0F
            payload_len = byte2 & 0x7F

            offset = 2
            if payload_len == 126:
                payload_len = struct.unpack('>H', buffer[2:4])[0]
                offset = 4
            elif payload_len == 127:
                payload_len = struct.unpack('>Q', buffer[2:10])[0]
                offset = 10

            if (byte2 & 0x80):
                offset += 4

            if len(buffer) < offset + payload_len:
                continue

            payload = buffer[offset:offset+payload_len]
            buffer = buffer[offset+payload_len:]

            if opcode == 0x1:  # Text
                return json.loads(payload.decode())
            elif opcode == 0x8:  # Close
                return None

        return None

    def _create_frame(self, payload: bytes) -> bytes:
        payload_len = len(payload)
        byte1 = 0x81  # FIN + TEXT

        if payload_len < 126:
            header = struct.pack('BB', 0x81, payload_len)
        elif payload_len < 65536:
            header = struct.pack('BBH', 0x81, 126, payload_len)
        else:
            header = struct.pack('BBQ', 0x81, 127, payload_len)

        return header + payload

    def close(self):
        if self.socket:
            self.socket.close()


# Chat Room Manager
class ChatRoomManager:
    """Manages chat rooms and users."""

    def __init__(self):
        self.rooms: Dict[str, Dict] = {}

    def create_room(self, name: str, password: str = None):
        if name not in self.rooms:
            self.rooms[name] = {
                'password': password,
                'users': set(),
                'messages': [],
                'created_at': time.time()
            }
            return True
        return False

    def join_room(self, room_name: str, username: str, password: str = None) -> bool:
        if room_name not in self.rooms:
            return False

        room = self.rooms[room_name]
        if room['password'] and room['password'] != password:
            return False

        room['users'].add(username)
        return True

    def leave_room(self, room_name: str, username: str):
        if room_name in self.rooms:
            self.rooms[room_name]['users'].discard(username)

    def send_message(self, room_name: str, username: str, content: str):
        if room_name in self.rooms:
            message = {
                'username': username,
                'content': content,
                'timestamp': time.time()
            }
            self.rooms[room_name]['messages'].append(message)

    def get_messages(self, room_name: str, limit: int = 50) -> List[Dict]:
        if room_name in self.rooms:
            return self.rooms[room_name]['messages'][-limit:]
        return []


# Example usage and demo
def demo_server():
    print("=" * 60)
    print("WEBSOCKET CHAT SERVER FROM SCRATCH")
    print("=" * 60)

    print("\n--- WebSocket Server Architecture ---")
    print("""
WebSocket Server Components:
1. HTTP Upgrade Handshake (RFC 6455)
2. Frame Parsing/Creation (RFC 6455)
3. Frame Types: Text, Binary, Ping/Pong, Close
4. Masking/Unmasking (Client->Server)
5. Room Management (Join/Leave/Broadcast)
5. Message Types: Join, Leave, Message, Whisper, System
    """)

    print("\n--- Frame Structure ---")
    print("""
WebSocket Frame Format:
  0                   1                   2                   3
  0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
 +-+-+-+-+-------+-+-------------+-------------------------------+
 |F|R|R|R| opcode|M| Payload len |    Extended payload length    |
 |I|S|S|R|  (4)  |A|     (7)     |             (16/64)           |
 |N|V|V|R|       |S|             |   (if payload len==126/127)   |
 | |1|2|3|       |K|             |                               |
 +-+-+-+-+-------+-+-------------+ - - - - - - - - - - - - - - - +
 |     Extended payload length continued, if payload len == 126/127 |
 + - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - +
 |                               Masking-key, if MASK set to 1     |
 + - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - +
 |                        Payload Data                             |
 +---------------------------------------------------------------+

Opcodes:
  0x0 - Continuation
  0x1 - Text
  0x2 - Binary
  0x8 - Close
  0x9 - Ping
  0xA - Pong
    """)

    print("\n--- Handshake Process ---")
    print("""
1. Client sends HTTP GET with Upgrade headers:
   GET /chat HTTP/1.1
   Upgrade: websocket
   Connection: Upgrade
   Sec-WebSocket-Key: <base64-key>
   Sec-WebSocket-Version: 13

2. Server responds with 101 Switching Protocols:
   HTTP/1.1 101 Switching Protocols
   Upgrade: websocket
   Connection: Upgrade
   Sec-WebSocket-Accept: <base64(SHA1(key + GUID))>

3. Bidirectional communication begins with framed messages
    """)

    print("\n--- Frame Encoding/Decoding ---")
    print("""
Frame creation (server->client, no masking):
  FIN=1, OPCODE=1 (text), MASK=0
  Payload length < 126: 2-byte header
  Payload length 126-65535: 4-byte header (extended 16-bit)
  Payload length >= 65536: 10-byte header (extended 64-bit)

Client->Server frames (masked):
  MASK=1, 4-byte masking key after length
  Payload XORed with masking key
    """)

    print("\n--- Message Types ---")
    print("""
Supported message types (JSON):
  {type: "join", username: "Alice", room: "general"}
  {type: "leave", room: "general"}
  {type: "message", room: "general", content: "Hello!"}
  {type: "whisper", target: "Bob", content: "Hi!"}
  {type: "rooms"}          - Request room list
  {type: "users", room: "general"}  - Request user list
    """)


def demo_frame_encoding():
    print("\n--- Frame Encoding/Decoding Demo ---")

    # Create a text frame
    payload = b"Hello, World!"

    # Create frame (FIN=1, OPCODE=1, no mask)
    payload_len = len(payload)
    byte1 = 0x81  # FIN=1, OPCODE=1

    if payload_len < 126:
        header = struct.pack('BB', 0x81, payload_len)
    elif payload_len < 65536:
        header = struct.pack('BBH', 0x81, 126, payload_len)
    else:
        header = struct.pack('BBQ', 0x81, 127, payload_len)

    frame = header + payload
    print(f"Frame bytes: {frame.hex()}")
    print(f"Frame length: {len(frame)} bytes")

    # Parse frame
    byte1, byte2 = frame[0], frame[1]
    fin = (byte1 & 0x80) != 0
    opcode = byte1 & 0x0F
    masked = (frame[1] & 0x80) != 0
    payload_len = byte2 & 0x7F

    print(f"FIN: {fin}, Opcode: {opcode}, Masked: {masked}, Length: {payload_len}")

    # Client frame (masked)
    payload = b"Hello"
    masking_key = b'abcd'
    masked_payload = bytes(b ^ masking_key[i % 4] for i, b in enumerate(payload))

    frame = struct.pack('BB', 0x81, 0x80 | len(payload)) + masking_key + masked_payload
    print(f"Masked frame: {frame.hex()}")

    # Decode masked
    byte1, byte2 = frame[0], frame[1]
    masked = (byte2 & 0x80) != 0
    payload_len = byte2 & 0x7F
    offset = 2
    masking_key = frame[offset:offset+4]
    payload = frame[offset+4:offset+4+payload_len]
    decoded = bytes(b ^ masking_key[i % 4] for i, b in enumerate(payload))
    print(f"Decoded: {decoded.decode()}")


def demo_client():
    print("\n--- WebSocket Client Example ---")
    print("""
# WebSocket Client Usage:
client = WebSocketClient("ws://localhost:8080/chat")
if client.connect():
    client.send({"type": "join", "username": "Alice", "room": "general"})
    client.send({"type": "message", "room": "general", "content": "Hello!"})

    while True:
        msg = client.receive()
        if msg:
            print(f"Received: {msg}")
        else:
            break
    client.close()
    """)


def demo_room_management():
    print("\n--- Room Management ---")

    manager = ChatRoomManager()

    # Create rooms
    manager.create_room("general")
    manager.create_room("random", password="secret")
    manager.create_room("tech")

    # Join rooms
    manager.join_room("general", "Alice")
    manager.join_room("general", "Bob")
    manager.join_room("tech", "Charlie")

    # Send messages
    manager.send_message("general", "Alice", "Hello everyone!")
    manager.send_message("general", "Bob", "Hi Alice!")
    manager.send_message("tech", "Charlie", "Python is awesome!")

    # Get messages
    print("General chat:")
    for msg in manager.get_messages("general"):
        print(f"  [{msg['timestamp']:.0f}] {msg['username']}: {msg['content']}")

    print("\nTech chat:")
    for msg in manager.get_messages("tech"):
        print(f"  [{msg['timestamp']:.0f}] {msg['username']}: {msg['content']}")

    # Leave room
    manager.leave_room("general", "Alice")


def main():
    print("=" * 60)
    print("WEBSOCKET CHAT SERVER FROM SCRATCH")
    print("=" * 60)

    demo_server()
    demo_frame_encoding()
    demo_client()
    demo_room_management()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try WebSocket (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  frame - frame encoding demo")
            print("  room - room management demo")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'frame':
                demo_frame_encoding()
            elif cmd == 'room':
                demo_room_management()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()