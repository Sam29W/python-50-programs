# Program 110: HTTP Server from Scratch

## Problem
Implement an HTTP/1.1 server from scratch using Python sockets.

## Approach
**HTTP Server**: Built on Python's socket module with full HTTP/1.1 support.
- Request parsing (method, path, headers, body, query params)
- Dynamic routing with parameter extraction
- Middleware chain (Logging, CORS, Auth, Rate Limiting)
- Static file serving
- Multi-threaded request handling
- Response building with proper headers
- File upload handling (multipart/form-data)

## How to Run
```bash
python 12-web-and-networking/110-http-server-from-scratch/main.py
```

## Sample Output
```
=== HTTP SERVER FROM SCRATCH ---

--- Basic HTTP Server ---
Server would run on http://localhost:8080
Endpoints:
  GET  /
  GET  /api/users
  GET  /api/users/{id}
  POST /api/users
  POST /echo
  GET  /headers
  GET  /query
  GET  /static/
```

## Try It Yourself
1. Implement HTTPS/TLS support
2. Add WebSocket support
3. Implement HTTP/2
4. Add request/response compression