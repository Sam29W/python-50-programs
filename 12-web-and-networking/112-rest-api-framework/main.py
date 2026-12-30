"""
REST API Framework from Scratch

Implementation of a REST API framework from scratch with routing,
request/response handling, serialization, validation, and middleware.
"""

import json
import re
import inspect
from typing: Dict, List, Any, Optional, Callable, Type, get_type_hints
from dataclasses import dataclass, field, fields
from abc import ABC, abstractmethod
from functools import wraps
from datetime import datetime
from enum import Enum
import uuid


class HTTPMethod(Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"
    OPTIONS = "OPTIONS"
    HEAD = "HEAD"


class HTTPStatus(Enum):
    OK = 200
    CREATED = 201
    NO_CONTENT = 204
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    CONFLICT = 409
    UNPROCESSABLE_ENTITY = 422
    INTERNAL_SERVER_ERROR = 500


@dataclass
class Request:
    method: str
    path: str
    query_params: Dict[str, str]
    path_params: Dict[str, str]
    headers: Dict[str, str]
    body: Any
    user: Any = None


@dataclass
class Response:
    status_code: int = 200
    body: Any = None
    headers: Dict[str, str] = field(default_factory=dict)

    def to_dict(self):
        return {
            'status': self.status_code,
            'body': self.body,
            'headers': self.headers
        }


class ValidationError(Exception):
    def __init__(self, errors: Dict[str, List[str]]):
        self.errors = errors
        super().__init__(str(errors))


class Field:
    """Base field class for validation."""

    def __init__(self, required: bool = False, default: Any = None,
                 validators: List[Callable] = None):
        self.required = required
        self.default = default
        self.validators = validators or []

    def validate(self, value: Any, field_name: str) -> Any:
        if value is None:
            if self.required:
                raise ValidationError({field_name: ["This field is required"]})
            return self.default

        value = self.clean(value)

        for validator in self.validators:
            validator(value)

        return value

    def clean(self, value: Any) -> Any:
        return value


class StringField(Field):
    def __init__(self, min_length: int = 0, max_length: int = None,
                 pattern: str = None, **kwargs):
        super().__init__(**kwargs)
        self.min_length = min_length
        self.max_length = max_length
        self.pattern = re.compile(pattern) if pattern else None

    def clean(self, value: Any) -> str:
        if not isinstance(value, str):
            raise ValidationError({"": ["Must be a string"]})

        if len(value) < self.min_length:
            raise ValidationError({"": [f"Must be at least {self.min_length} characters"]})

        if self.max_length and len(value) > self.max_length:
            raise ValidationError({"": [f"Must be at most {self.max_length} characters"]})

        if self.pattern and not self.pattern.match(value):
            raise ValidationError({"": [f"Does not match pattern"]})

        return value


class IntegerField(Field):
    def __init__(self, min_value: int = None, max_value: int = None, **kwargs):
        super().__init__(**kwargs)
        self.min_value = min_value
        self.max_value = max_value

    def clean(self, value: Any) -> int:
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValidationError({"": ["Must be an integer"]})

        if self.min_value is not None and value < self.min_value:
            raise ValidationError({"": [f"Must be >= {self.min_value}"]})

        if self.max_value is not None and value > self.max_value:
            raise ValidationError({"": [f"Must be <= {self.max_value}"]})

        return value


class FloatField(Field):
    def __init__(self, min_value: float = None, max_value: float = None, **kwargs):
        super().__init__(**kwargs)
        self.min_value = min_value
        self.max_value = max_value

    def clean(self, value: Any) -> float:
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValidationError({"": ["Must be a number"]})

        if self.min_value is not None and value < self.min_value:
            raise ValidationError({"": [f"Must be >= {self.min_value}"]})

        if self.max_value is not None and value > self.max_value:
            raise ValidationError({"": [f"Must be <= {self.max_value}"]})

        return value


class BooleanField(Field):
    def clean(self, value: Any) -> bool:
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ('true', '1', 'yes', 'on')
        if isinstance(value, (int, float)):
            return bool(value)
        raise ValidationError({"": ["Must be a boolean"]})


class DateTimeField(Field):
    def __init__(self, format: str = "%Y-%m-%dT%H:%M:%S", **kwargs):
        super().__init__(**kwargs)
        self.format = format

    def clean(self, value: Any) -> datetime:
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            try:
                return datetime.strptime(value, self.format)
            except ValueError:
                pass
        raise ValidationError({"": [f"Invalid datetime format, expected {self.format}"]})


class ListField(Field):
    def __init__(self, item_field: Field = None, **kwargs):
        super().__init__(**kwargs)
        self.item_field = item_field

    def clean(self, value: Any) -> List:
        if not isinstance(value, list):
            raise ValidationError({"": ["Must be a list"]})

        if self.item_field:
            return [self.item_field.clean(item) for item in value]
        return value


class DictField(Field):
    def __init__(self, schema: Dict[str, Field] = None, **kwargs):
        super().__init__(**kwargs)
        self.schema = schema or {}

    def clean(self, value: Any) -> Dict:
        if not isinstance(value, dict):
            raise ValidationError({"": ["Must be an object"]})

        result = {}
        for key, field in self.schema.items():
            if key in value:
                result[key] = field.validate(value[key], key)
            elif field.required:
                raise ValidationError({key: ["This field is required"]})
            else:
                result[key] = field.default
        return result


class Serializer:
    """Base serializer for request/response validation."""

    def __init__(self, data: Dict = None, instance: Any = None, partial: bool = False):
        self.data = data or {}
        self.instance = instance
        self.partial = partial
        self.errors = {}
        self.validated_data = {}

    def get_fields(self) -> Dict[str, Field]:
        return {}

    def is_valid(self, raise_exception: bool = False) -> bool:
        self.errors = {}
        self.validated_data = {}
        fields = self.get_fields()

        for field_name, field in fields.items():
            value = self.data.get(field_name)

            if not self.partial and field.required and field_name not in self.data:
                self.errors[field_name] = ["This field is required"]
                continue

            if value is not None or (not self.partial and field.required):
                try:
                    self.validated_data[field_name] = field.validate(value, field_name)
                except ValidationError as e:
                    self.errors[field_name] = e.errors.get(field_name, [str(e)])

        is_valid = len(self.errors) == 0

        if not is_valid and raise_exception:
            raise ValidationError(self.errors)

        return is_valid

    def save(self) -> Any:
        if self.instance:
            for key, value in self.validated_data.items():
                setattr(self.instance, key, value)
            return self.instance
        return self.validated_data


class Model:
    """Simple model base class."""

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def to_dict(self) -> Dict:
        return {k: v for k, v in self.__dict__.items() if not k.startswith('_')}


class APIView:
    """Base class for API views."""

    serializer_class = None
    permission_classes = []
    authentication_classes = []

    def __init__(self):
        self.request = None
        self.kwargs = {}

    def get_serializer(self, *args, **kwargs):
        if self.serializer_class:
            return self.serializer_class(*args, **kwargs)
        return None

    def get_object(self) -> Any:
        return None

    def get_queryset(self) -> List:
        return []

    def dispatch(self, request: 'Request', *args, **kwargs) -> 'Response':
        self.request = request
        self.kwargs = kwargs

        # Check authentication
        for auth_class in self.authentication_classes:
            auth = auth_class()
            if not auth.authenticate(request):
                return Response(401, {"error": "Authentication required"})

        # Check permissions
        for perm_class in self.permission_classes:
            perm = perm_class()
            if not perm.has_permission(request, self):
                return Response(403, {"error": "Permission denied"})

        # Dispatch to method handler
        handler = getattr(self, request.method.lower(), None)
        if not handler:
            return Response(405, {"error": "Method not allowed"})

        try:
            response = handler(request, *args, **kwargs)
        except ValidationError as e:
            return Response(422, {"errors": e.errors})
        except Exception as e:
            return Response(500, {"error": str(e)})

        return response


class GenericAPIView(APIView):
    """Generic API view with common CRUD operations."""

    queryset = []
    serializer_class = None
    lookup_field = 'id'

    def get_queryset(self) -> List:
        return self.queryset

    def get_object(self) -> Any:
        lookup_value = self.kwargs.get(self.lookup_field)
        for obj in self.get_queryset():
            if getattr(obj, self.lookup_field, None) == lookup_value:
                return obj
        return None

    def list(self, request: Request) -> Response:
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(200, serializer.data if hasattr(serializer, 'data') else queryset)

    def create(self, request: Request) -> Response:
        serializer = self.get_serializer(data=request.body)
        if serializer.is_valid(raise_exception=True):
            instance = serializer.save()
            return Response(201, instance.to_dict() if hasattr(instance, 'to_dict') else instance)
        return Response(422, {"errors": serializer.errors})

    def retrieve(self, request: Request) -> Response:
        obj = self.get_object()
        if not obj:
            return Response(404, {"error": "Not found"})
        serializer = self.get_serializer(obj)
        return Response(200, serializer.data if hasattr(serializer, 'data') else obj.to_dict())

    def update(self, request: Request) -> Response:
        obj = self.get_object()
        if not obj:
            return Response(404, {"error": "Not found"})

        serializer = self.get_serializer(instance=obj, data=request.body, partial=False)
        if serializer.is_valid(raise_exception=True):
            instance = serializer.save()
            return Response(200, instance.to_dict() if hasattr(instance, 'to_dict') else instance)
        return Response(422, {"errors": serializer.errors})

    def partial_update(self, request: Request) -> Response:
        obj = self.get_object()
        if not obj:
            return Response(404, {"error": "Not found"})

        serializer = self.get_serializer(instance=obj, data=request.body, partial=True)
        if serializer.is_valid(raise_exception=True):
            instance = serializer.save()
            return Response(200, instance.to_dict() if hasattr(instance, 'to_dict') else instance)
        return Response(422, {"errors": serializer.errors})

    def destroy(self, request: Request) -> Response:
        obj = self.get_object()
        if not obj:
            return Response(404, {"error": "Not found"})

        # In real implementation, remove from queryset
        return Response(204, None)


class ViewSet(GenericAPIView):
    """ViewSet combining all CRUD operations."""

    def dispatch(self, request: 'Request', *args, **kwargs) -> Response:
        # Map HTTP methods to actions
        action_map = {
            'GET': 'list' if not self.kwargs.get('pk') else 'retrieve',
            'POST': 'create',
            'PUT': 'update',
            'PATCH': 'partial_update',
            'DELETE': 'destroy',
        }

        action = action_map.get(request.method)
        if action:
            handler = getattr(self, action, None)
            if handler:
                return handler(request)

        return Response(405, {"error": "Method not allowed"})


class Router:
    """URL Router with parameter extraction."""

    def __init__(self):
        self.routes = []
        self.viewsets = []

    def register(self, prefix: str, viewset: ViewSet, basename: str = None):
        """Register a ViewSet with automatic URL routing."""
        basename = basename or prefix.rstrip('/')
        self.viewsets.append((prefix, viewset, basename))

    def add_route(self, method: str, path: str, handler: Callable, name: str = None):
        # Convert path pattern to regex
        pattern = path
        param_names = []

        def replace_param(match):
            param_names.append(match.group(1))
            return r'([^/]+)'

        pattern = re.sub(r'\{([^}]+)\}', replace_param, pattern)
        pattern = '^' + pattern + '$'

        self.routes.append({
            'method': method,
            'pattern': re.compile(pattern),
            'handler': handler,
            'params': param_names,
            'name': name
        })

    def match(self, method: str, path: str) -> Tuple[Optional[Callable], Dict[str, str]]:
        # Check viewsets first
        for prefix, viewset, basename in self.viewsets:
            if path.startswith(prefix):
                # Strip prefix and delegate to viewset
                remaining = path[len(prefix):].lstrip('/')
                if not remaining:
                    remaining = ''
                # Create mock request for viewset
                return None, {}

        # Check regular routes
        for route in self.routes:
            if route['method'] == method:
                match = route['pattern'].match(path)
                if match:
                    params = dict(zip(route['params'], match.groups()))
                    return route['handler'], params

        return None, {}


class API:
    """Main API application."""

    def __init__(self, title: str = "API", version: str = "1.0.0"):
        self.title = title
        self.version = version
        self.router = Router()
        self.middlewares = []
        self.exception_handlers = {}

    def add_middleware(self, middleware: Callable):
        self.middlewares.append(middleware)

    def add_exception_handler(self, exc_type: Type[Exception], handler: Callable):
        self.exception_handlers[exc_type] = handler

    def route(self, method: str, path: str, name: str = None):
        def decorator(handler: Callable):
            self.router.add_route(method, path, handler, name)
            return handler
        return decorator

    def get(self, path: str, name: str = None):
        return self.route('GET', path, name)

    def post(self, path: str, name: str = None):
        return self.route('POST', path, name)

    def put(self, path: str, name: str = None):
        return self.route('PUT', path, name)

    def delete(self, path: str, name: str = None):
        return self.route('DELETE', path, name)

    def include_router(self, router: Router, prefix: str = ""):
        for route in router.routes:
            new_path = prefix + route['pattern'].pattern.lstrip('^').rstrip('$')
            self.router.routes.append({
                'method': route['method'],
                'pattern': re.compile('^' + prefix + route['pattern'].pattern.lstrip('^').rstrip('$')),
                'handler': route['handler'],
                'params': route['params'],
                'name': route['name']
            })

    def handle_request(self, request: Request) -> Response:
        # Apply middlewares
        for middleware in self.middlewares:
            response = middleware(request)
            if response:
                return response

        # Route request
        handler, path_params = self.router.match(request.method, request.path)
        request.path_params = path_params

        if not handler:
            return Response(404, {"error": "Not found"})

        try:
            return handler(request)
        except ValidationError as e:
            return Response(422, {"errors": e.errors})
        except Exception as e:
            handler = self.exception_handlers.get(type(e))
            if handler:
                return handler(request, e)
            return Response(500, {"error": "Internal server error"})


# Example Serializers and Models
class User(Model):
    def __init__(self, id: int = None, name: str = "", email: str = "", age: int = 0):
        super().__init__(id=id, name=name, email=email, age=age)


class UserSerializer(Serializer):
    id = IntegerField(read_only=True)
    name = StringField(required=True, min_length=1, max_length=100)
    email = StringField(required=True, pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    age = IntegerField(min_value=0, max_value=150)

    def get_fields(self):
        return {
            'id': IntegerField(read_only=True),
            'name': StringField(required=True, min_length=1, max_length=100),
            'email': StringField(required=True, pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'),
            'age': IntegerField(min_value=0, max_value=150),
        }


# Demo API
def create_demo_api():
    api = API(title="Demo API", version="1.0.0")

    # In-memory storage
    users_db = [
        User(id=1, name="Alice", email="alice@example.com", age=30),
        User(id=2, name="Bob", email="bob@example.com", age=25),
        User(id=3, name="Charlie", email="charlie@example.com", age=35),
    ]
    next_id = 4

    @api.get("/")
    def root(request):
        return Response(200, {"message": "Welcome to the API", "version": api.version})

    @api.get("/health")
    def health(request):
        return Response(200, {"status": "ok", "timestamp": datetime.now().isoformat()})

    @api.get("/users")
    def list_users(request):
        serializer = UserSerializer(users_db, many=True)
        return Response(200, [u.to_dict() for u in users_db])

    @api.get("/users/{id}")
    def get_user(request):
        user_id = int(request.path_params.get('id', 0))
        user = next((u for u in users_db if u.id == user_id), None)
        if not user:
            return Response(404, {"error": "User not found"})
        serializer = UserSerializer(user)
        return Response(200, user.to_dict())

    @api.post("/users")
    def create_user(request):
        nonlocal next_id
        serializer = UserSerializer(data=request.body)
        if serializer.is_valid(raise_exception=True):
            user = User(id=next_id, **serializer.validated_data)
            next_id += 1
            users_db.append(user)
            return Response(201, user.to_dict())
        return Response(422, {"errors": serializer.errors})

    @api.put("/users/{id}")
    def update_user(request):
        user_id = int(request.path_params.get('id', 0))
        user = next((u for u in users_db if u.id == user_id), None)
        if not user:
            return Response(404, {"error": "User not found"})

        serializer = UserSerializer(instance=user, data=request.body)
        if serializer.is_valid(raise_exception=True):
            for key, value in serializer.validated_data.items():
                setattr(user, key, value)
            return Response(200, user.to_dict())
        return Response(422, {"errors": serializer.errors})

    @api.delete("/users/{id}")
    def delete_user(request):
        user_id = int(request.path_params.get('id', 0))
        global users_db
        users_db = [u for u in users_db if u.id != user_id]
        return Response(204, None)

    return api


def demo_basic_usage():
    print("--- Basic API Usage ---")

    api = create_demo_api()

    # Simulate requests
    class MockRequest:
        def __init__(self, method, path, body=None, query_params=None, path_params=None):
            self.method = method
            self.path = path
            self.body = body
            self.query_params = query_params or {}
            self.path_params = path_params or {}
            self.headers = {}

    # Test GET /
    req = MockRequest("GET", "/")
    resp = api.handle_request(req)
    print(f"GET /: {resp.status_code} - {resp.body}")

    # Test GET /users
    req = MockRequest("GET", "/users")
    resp = api.handle_request(req)
    print(f"GET /users: {resp.status_code} - {len(resp.body)} users")

    # Test GET /users/1
    req = MockRequest("GET", "/users/1", path_params={'id': '1'})
    resp = api.handle_request(req)
    print(f"GET /users/1: {resp.status_code} - {resp.body}")

    # Test POST /users
    req = MockRequest("POST", "/users", body={"name": "David", "email": "david@example.com", "age": 28})
    resp = api.handle_request(req)
    print(f"POST /users: {resp.status_code} - {resp.body}")

    # Test PUT /users/1
    req = MockRequest("PUT", "/users/1", body={"name": "Alice Updated", "age": 31}, path_params={'id': '1'})
    resp = api.handle_request(req)
    print(f"PUT /users/1: {resp.status_code} - {resp.body}")

    # Test DELETE /users/1
    req = MockRequest("DELETE", "/users/1", path_params={'id': '1'})
    resp = api.handle_request(req)
    print(f"DELETE /users/1: {resp.status_code}")


def demo_serializer():
    print("\n--- Serializer Validation ---")

    # Valid data
    data = {"name": "Alice", "email": "alice@example.com", "age": 30}
    serializer = UserSerializer(data=data)
    print(f"Valid data: {serializer.is_valid()}")
    if serializer.is_valid():
        print(f"Validated: {serializer.validated_data}")

    # Invalid data
    invalid_data = {"name": "", "email": "invalid", "age": 200}
    serializer = UserSerializer(data=invalid_data)
    print(f"Invalid data: {serializer.is_valid()}")
    print(f"Errors: {serializer.errors}")

    # Partial update
    partial_data = {"age": 31}
    serializer = UserSerializer(instance=User(id=1, name="Alice", email="alice@example.com", age=30),
                               data=partial_data, partial=True)
    print(f"Partial update: {serializer.is_valid()}")
    if serializer.is_valid():
        user = serializer.save()
        print(f"Updated: {user.to_dict()}")


def demo_validation():
    print("\n--- Field Validation ---")

    class ProductSerializer(Serializer):
        name = StringField(required=True, min_length=3, max_length=100)
        price = FloatField(min_value=0, max_value=10000)
        quantity = IntegerField(min_value=0, max_value=10000)
        tags = ListField(item_field=StringField(max_length=50))
        metadata = DictField(schema={
            "color": StringField(max_length=20),
            "weight": FloatField(min_value=0)
        })

    # Valid data
    valid_data = {
        "name": "Laptop",
        "price": 999.99,
        "quantity": 10,
        "tags": ["electronics", "computer"],
        "metadata": {"color": "silver", "weight": 2.5}
    }

    serializer = ProductSerializer(data=valid_data)
    print(f"Valid product: {serializer.is_valid()}")
    if serializer.is_valid():
        print(f"Validated: {serializer.validated_data}")

    # Invalid data
    invalid_data = {
        "name": "AB",
        "price": -100,
        "quantity": -1,
        "tags": ["a" * 60],
        "metadata": {"color": "red", "weight": -1}
    }

    serializer = ProductSerializer(data=invalid_data)
    print(f"Invalid product: {serializer.is_valid()}")
    print(f"Errors: {serializer.errors}")


def demo_nested_serialization():
    print("\n--- Nested Serialization ---")

    class OrderItemSerializer(Serializer):
        product_id = IntegerField(required=True, min_value=1)
        quantity = IntegerField(required=True, min_value=1)
        price = FloatField(required=True, min_value=0)

    class OrderSerializer(Serializer):
        id = IntegerField(read_only=True)
        customer_email = StringField(required=True, pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')
        items = ListField(item_field=DictField(schema={
            'product_id': IntegerField(required=True),
            'quantity': IntegerField(required=True, min_value=1),
            'price': FloatField(required=True, min_value=0)
        }), required=True, min_length=1)
        total = FloatField(read_only=True)
        status = StringField(default="pending")

    data = {
        "customer_email": "customer@example.com",
        "items": [
            {"product_id": 1, "quantity": 2, "price": 29.99},
            {"product_id": 2, "quantity": 1, "price": 49.99}
        ]
    }

    serializer = OrderSerializer(data=data)
    print(f"Order valid: {serializer.is_valid()}")
    if serializer.is_valid():
        total = sum(item['quantity'] * item['price'] for item in serializer.validated_data['items'])
        serializer.validated_data['total'] = total
        print(f"Order total: ${total:.2f}")


def demo_router():
    print("\n--- Router ---")

    router = Router()

    def user_list(request):
        return {"users": []}

    def user_detail(request):
        return {"id": request.path_params['id']}

    def post_detail(request):
        return {"post": request.path_params['post_id'], "comment": request.path_params['comment_id']}

    router.get('/users', user_list)
    router.get('/users/{id}', user_detail)
    router.get('/posts/{post_id}/comments/{comment_id}', post_detail)

    # Test matching
    handler, params = router.match('GET', '/users')
    print(f"/users -> {handler.__name__}, params: {params}")

    handler, params = router.match('GET', '/users/123')
    print(f"/users/123 -> {handler.__name__}, params: {params}")

    handler, params = router.match('GET', '/posts/1/comments/5')
    print(f"/posts/1/comments/5 -> {handler.__name__}, params: {params}")

    handler, params = router.match('POST', '/users')
    print(f"POST /users -> {handler}")


def demo_viewset():
    print("\n--- ViewSet ---")

    class PostViewSet(ViewSet):
        queryset = [
            {"id": 1, "title": "First Post", "content": "Hello World"},
            {"id": 2, "title": "Second Post", "content": "Another Post"},
        ]
        serializer_class = Serializer
        lookup_field = 'id'

    viewset = PostViewSet()

    class MockRequest:
        def __init__(self, method, path, body=None, path_params=None):
            self.method = method
            self.path = path
            self.body = body
            self.path_params = path_params or {}
            self.headers = {}
            self.query_params = {}

    # Test list
    req = MockRequest("GET", "/posts")
    resp = viewset.dispatch(req)
    print(f"GET /posts: {resp.status_code} - {len(resp.body)} posts")

    # Test retrieve
    req = MockRequest("GET", "/posts/1", path_params={'id': '1'})
    resp = viewset.dispatch(req)
    print(f"GET /posts/1: {resp.status_code} - {resp.body}")

    # Test create
    req = MockRequest("POST", "/posts", body={"title": "New Post", "content": "Content"})
    resp = viewset.dispatch(req)
    print(f"POST /posts: {resp.status_code}")


def main():
    print("=" * 60)
    print("REST API FRAMEWORK FROM SCRATCH")
    print("=" * 60)

    demo_basic_usage()
    demo_serializer()
    demo_validation()
    demo_nested_serialization()
    demo_router()
    demo_viewset()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try API framework (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  api - run demo API")
            print("  serializer - test serializer")
            print("  validate - test validation")
            print("  router - test router")
            print("  viewset - test viewset")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'api':
                demo_basic_usage()
            elif cmd == 'serializer':
                demo_serializer()
            elif cmd == 'validate':
                demo_validation()
            elif cmd == 'router':
                demo_router()
            elif cmd == 'viewset':
                demo_viewset()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()