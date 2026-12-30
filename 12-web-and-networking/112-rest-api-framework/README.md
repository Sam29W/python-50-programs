# Program 112: REST API Framework from Scratch

## Problem
Implement a REST API framework from scratch with routing, serialization, validation, and viewsets.

## Approach
**REST Framework**: Django REST Framework-inspired implementation.
- Serializers with field validation
- Generic views and ViewSets
- Router with dynamic URL patterns
- Request/Response handling
- Middleware support

## How to Run
```bash
python 12-web-and-networking/112-rest-api-framework/main.py
```

## Sample Output
```
=== REST API FRAMEWORK FROM SCRATCH ===

--- Basic API Usage ---
GET /: 200 - {'message': 'Welcome to the API', 'version': '1.0.0'}
GET /users: 200 - 3 users
GET /users/1: 200 - {'id': 1, 'name': 'Alice', 'email': 'alice@example.com', 'age': 30}
```

## Try It Yourself
1. Implement API versioning
2. Add pagination support
3. Implement rate limiting middleware
4. Add OpenAPI/Swagger generation