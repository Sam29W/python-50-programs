# Program 111: WebSocket Chat Server from Scratch

## Problem
Implement a WebSocket server from scratch for real-time bidirectional communication.

## Approach
**WebSocket Server**: Built on Python sockets implementing RFC 6455.
- HTTP upgrade handshake
- Frame parsing/creation (text, binary, ping/pong, close)
- Masking/unmasking for client-to-server frames
- Room management (join/leave/broadcast)
- Message types: join, leave, message, whisper, system

## How to Run
```bash
python 12-web-and-networking/111-websocket-chat-server/main.py
```

## Sample Output
```
=== WEBSOCKET CHAT SERVER FROM SCRATCH ===

--- WebSocket Server Architecture ---
WebSocket Server Components:
1. HTTP Upgrade Handshake (RFC 6455)
2. Frame Parsing/Creation (RFC 6455)
3. Frame Types: Text, Binary, Ping/Pong, Close
4. Masking/Unmasking (Client->Server)
5. Room Management (Join/Leave/Broadcast)
5. Message Types: Join, Leave, Message, Whisper, System
```

## Try It Yourself
1. Implement WebSocket compression (permessage-deflate)
2. Add message persistence (database)
3. Implement presence indicators
4. Add message history/replay