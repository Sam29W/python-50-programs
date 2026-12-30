"""
GraphQL Server from Scratch

Implementation of a GraphQL server from scratch with schema parsing,
query execution, type system, and resolvers.
"""

import json
import re
from typing: Dict, List, Any, Optional, Callable, Union, get_type_hints
from dataclasses import dataclass, field
from typing import get_origin, get_args
from collections import OrderedDict
from functools import wraps
from datetime import datetime
from enum import Enum


# GraphQL Type System
class GraphQLType:
    """Base class for GraphQL types."""
    pass


class ScalarType(GraphQLType):
    """Scalar types: String, Int, Float, Boolean, ID."""

    def __init__(self, name: str, serialize: Callable = None, parse_value: Callable = None,
                 parse_literal: Callable = None, description: str = None):
        self.name = name
        self.serialize = serialize or (lambda x: x)
        self.parse_value = parse_value or (lambda x: x)
        self.parse_literal = parse_literal or (lambda x: x)
        self.description = description


class ObjectType(GraphQLType):
    """Object type with fields."""

    def __init__(self, name: str, fields: Dict[str, 'Field'] = None,
                 interfaces: List['InterfaceType'] = None, description: str = None):
        self.name = name
        self.fields = fields or {}
        self.interfaces = interfaces or []
        self.description = description

    def get_field(self, name: str) -> Optional['Field']:
        return self.fields.get(name)


class InterfaceType(GraphQLType):
    """Interface type."""

    def __init__(self, name: str, fields: Dict[str, 'Field'] = None, description: str = None):
        self.name = name
        self.fields = fields or {}
        self.description = description


class UnionType(GraphQLType):
    """Union type."""

    def __init__(self, name: str, types: List[ObjectType] = None, description: str = None):
        self.name = name
        self.types = types or []
        self.description = description


class EnumType(GraphQLType):
    """Enum type."""

    def __init__(self, name: str, values: Dict[str, Any] = None, description: str = None):
        self.name = name
        self.values = values or {}
        self.description = description


class InputObjectType(GraphQLType):
    """Input object type."""

    def __init__(self, name: str, fields: Dict[str, 'InputField'] = None, description: str = None):
        self.name = name
        self.fields = fields or {}
        self.description = description


class Field:
    """GraphQL field with type and resolver."""

    def __init__(self, type: GraphQLType, args: Dict[str, 'Argument'] = None,
                 resolver: Callable = None, description: str = None,
                 deprecation_reason: str = None):
        self.type = type
        self.args = args or {}
        self.resolver = resolver
        self.description = description
        self.deprecation_reason = deprecation_reason


class InputField:
    """Input field for input objects."""

    def __init__(self, type: GraphQLType, default_value: Any = None, description: str = None):
        self.type = type
        self.default_value = default_value
        self.description = description


class Argument:
    """Argument for fields."""

    def __init__(self, type: GraphQLType, default_value: Any = None, description: str = None):
        self.type = type
        self.default_value = default_value
        self.description = description


# Built-in scalars
GraphQLString = ScalarType("String",
    serialize=lambda x: str(x),
    parse_value=lambda x: str(x),
    parse_literal=lambda x: x)

GraphQLInt = ScalarType("Int",
    serialize=lambda x: int(x),
    parse_value=lambda x: int(x),
    parse_literal=lambda x: int(x))

GraphQLFloat = ScalarType("Float",
    serialize=lambda x: float(x),
    parse_value=lambda x: float(x),
    parse_literal=lambda x: float(x))

GraphQLBoolean = ScalarType("Boolean",
    serialize=lambda x: bool(x),
    parse_value=lambda x: bool(x),
    parse_literal=lambda x: x.lower() == 'true')

GraphQLID = ScalarType("ID",
    serialize=lambda x: str(x),
    parse_value=lambda x: str(x),
    parse_literal=lambda x: x)


# Schema
class Schema:
    """GraphQL Schema."""

    def __init__(self, query: ObjectType = None, mutation: ObjectType = None,
                 subscription: ObjectType = None, types: List[GraphQLType] = None):
        self.query = query
        self.mutation = mutation
        self.subscription = subscription
        self.types = types or []
        self._type_map = {}

        if query:
            self._collect_types(query)
        if mutation:
            self._collect_types(mutation)
        if subscription:
            self._collect_types(subscription)
        for t in self.types:
            self._collect_types(t)

    def _collect_types(self, type_obj: GraphQLType):
        if type_obj.name in self._type_map:
            return
        self._type_map[type_obj.name] = type_obj

        if isinstance(type_obj, ObjectType):
            for field in type_obj.fields.values():
                self._collect_types(field.type)
                for arg in field.args.values():
                    self._collect_types(arg.type)
        elif isinstance(type_obj, InterfaceType):
            for field in type_obj.fields.values():
                self._collect_types(field.type)
                for arg in field.args.values():
                    self._collect_types(arg.type)
        elif isinstance(type_obj, UnionType):
            for t in type_obj.types:
                self._collect_types(t)
        elif isinstance(type_obj, InputObjectType):
            for field in type_obj.fields.values():
                self._collect_types(field.type)

    def get_type(self, name: str) -> Optional[GraphQLType]:
        return self._type_map.get(name)


# GraphQL Parser (Simplified)
class GraphQLParser:
    """Simplified GraphQL parser."""

    def __init__(self, schema: Schema):
        self.schema = schema

    def parse(self, query: str) -> Dict:
        """Parse GraphQL query into AST (simplified)."""
        # This is a very simplified parser
        # Real implementation would use a proper parser
        return {
            'query': query.strip(),
            'operation': 'query',
            'fields': self._extract_fields(query)
        }

    def _extract_fields(self, query: str) -> List[Dict]:
        # Very simplified field extraction
        fields = []
        # This is a placeholder - real parser would be much more complex
        return fields


# Execution Engine
class ExecutionEngine:
    """GraphQL execution engine."""

    def __init__(self, schema: Schema):
        self.schema = schema

    def execute(self, query: str, root_value: Any = None, context: Dict = None,
                variables: Dict = None) -> Dict:
        """Execute a GraphQL query."""
        # Parse query (simplified)
        # Execute operation
        # Return result
        return {
            'data': {},
            'errors': []
        }

    def execute_sync(self, query: str, root_value: Any = None, context: Dict = None,
                     variables: Dict = None) -> Dict:
        """Execute a GraphQL query synchronously."""
        return self.execute(query, root_value, context, variables)


# GraphQL Server
class GraphQLServer:
    """GraphQL HTTP Server."""

    def __init__(self, schema: Schema, context_factory: Callable = None):
        self.schema = schema
        self.executor = ExecutionEngine(schema)
        self.context_factory = context_factory or (lambda req: {})

    def handle_request(self, request: Dict) -> Dict:
        """Handle GraphQL HTTP request."""
        query = request.get('query', '')
        variables = request.get('variables', {})
        operation_name = request.get('operationName')
        context = self.schema.get_type('context') or {}

        result = self.execute(query, variables, context)
        return result

    def execute(self, query: str, variables: Dict = None, context: Dict = None) -> Dict:
        """Execute GraphQL query."""
        return self.executor.execute(query, None, context, variables)


# Type Definitions Helper
def object_type(name: str, fields: Dict = None, **kwargs) -> ObjectType:
    """Decorator to create ObjectType."""
    if fields is None:
        fields = {}
    return ObjectType(name, fields, **kwargs)


def field(type: GraphQLType, args: Dict = None, resolver: Callable = None,
          description: str = None) -> Field:
    return Field(type, args, resolver, description)


def arg(type: GraphQLType, default: Any = None, description: str = None) -> Argument:
    return Argument(type, default, description)


def input_field(type: GraphQLType, default: Any = None, description: str = None) -> InputField:
    return InputField(type, default, description)


def input_object_type(name: str, fields: Dict = None, **kwargs) -> InputObjectType:
    if fields is None:
        fields = {}
    return InputObjectType(name, fields, **kwargs)


# Example: Building a Blog Schema
def create_blog_schema() -> Schema:
    """Create a blog GraphQL schema."""

    # Define Post type
    Post = ObjectType("Post", {
        'id': Field(GraphQLID, resolver=lambda obj, info: obj.get('id')),
        'title': Field(GraphQLString, resolver=lambda obj, info: obj.get('title')),
        'content': Field(GraphQLString, resolver=lambda obj, info: obj.get('content')),
        'author': Field(lambda: User, resolver=lambda obj, info: obj.get('author')),
        'publishedAt': Field(GraphQLString, resolver=lambda obj, info: obj.get('publishedAt')),
        'tags': Field(ListType(GraphQLString), resolver=lambda obj, info: obj.get('tags', [])),
    })

    # Define User type
    User = ObjectType("User", {
        'id': Field(GraphQLID, resolver=lambda obj, info: obj.get('id')),
        'name': Field(GraphQLString, resolver=lambda obj, info: obj.get('name')),
        'email': Field(GraphQLString, resolver=lambda obj, info: obj.get('email')),
        'posts': Field(ListType(Post), resolver=lambda obj, info: obj.get('posts', [])),
    })

    # Update Post's author field to use User
    Post.fields['author'].type = User

    # Query type
    Query = ObjectType("Query", {
        'post': Field(Post, args={
            'id': Argument(GraphQLID, description="Post ID")
        }, resolver=lambda obj, info, id: get_post(id)),
        'posts': Field(ListType(Post), args={
            'limit': Argument(GraphQLInt, default_value=10),
            'offset': Argument(GraphQLInt, default_value=0)
        }, resolver=lambda obj, info, limit, offset: get_posts(limit, offset)),
        'user': Field(User, args={
            'id': Argument(GraphQLID)
        }, resolver=lambda obj, info, id: get_user(id)),
        'users': Field(ListType(User), resolver=lambda obj, info: get_users()),
    })

    # Mutation type
    Mutation = ObjectType("Mutation", {
        'createPost': Field(Post, args={
            'title': Argument(GraphQLString),
            'content': Argument(GraphQLString),
            'authorId': Argument(GraphQLID),
        }, resolver=lambda obj, info, title, content, authorId: create_post(title, content, authorId)),
        'updatePost': Field(Post, args={
            'id': Argument(GraphQLID),
            'title': Argument(GraphQLString),
            'content': Argument(GraphQLString),
        }, resolver=lambda obj, info, id, title=None, content=None: update_post(id, title, content)),
        'deletePost': Field(GraphQLBoolean, args={
            'id': Argument(GraphQLID)
        }, resolver=lambda obj, info, id: delete_post(id)),
    })

    return Schema(query=Query, mutation=Mutation)


# List and NonNull type wrappers
class ListType:
    def __init__(self, of_type: GraphQLType):
        self.of_type = of_type
        self.name = f"[{of_type.name}]"


class NonNullType:
    def __init__(self, of_type: GraphQLType):
        self.of_type = of_type
        self.name = f"{of_type.name}!"


# GraphQL Types
GraphQLBoolean = ScalarType("Boolean",
    serialize=lambda x: bool(x),
    parse_value=lambda x: bool(x),
    parse_literal=lambda x: x.lower() == 'true')


# Helper functions for schema
def get_post(id: str) -> Optional[Dict]:
    posts = {
        "1": {"id": "1", "title": "Hello World", "content": "My first post", "authorId": "1", "publishedAt": "2024-01-01", "tags": ["hello", "world"]},
        "2": {"id": "2", "title": "GraphQL Intro", "content": "Learning GraphQL", "authorId": "2", "publishedAt": "2024-01-02", "tags": ["graphql", "tutorial"]},
    }
    return posts.get(id)


def get_posts(limit: int = 10, offset: int = 0) -> List[Dict]:
    posts = [
        {"id": "1", "title": "Hello World", "content": "My first post", "authorId": "1", "publishedAt": "2024-01-01", "tags": ["hello", "world"]},
        {"id": "2", "title": "GraphQL Intro", "content": "Learning GraphQL", "authorId": "2", "publishedAt": "2024-01-02", "tags": ["graphql", "tutorial"]},
        {"id": "3", "title": "Advanced GraphQL", "content": "Deep dive", "authorId": "1", "publishedAt": "2024-01-03", "tags": ["graphql", "advanced"]},
    }
    return posts[offset:offset+limit]


def get_user(id: str) -> Optional[Dict]:
    users = {
        "1": {"id": "1", "name": "Alice", "email": "alice@example.com", "posts": ["1", "3"]},
        "2": {"id": "2", "name": "Bob", "email": "bob@example.com", "posts": ["2"]},
    }
    return users.get(id)


def get_users() -> List[Dict]:
    return [
        {"id": "1", "name": "Alice", "email": "alice@example.com", "posts": ["1", "3"]},
        {"id": "2", "name": "Bob", "email": "bob@example.com", "posts": ["2"]},
    ]


def create_post(title: str, content: str, authorId: str) -> Dict:
    new_id = str(len({"1", "2", "3"}) + 1)
    return {
        "id": new_id,
        "title": title,
        "content": content,
        "authorId": authorId,
        "publishedAt": datetime.now().isoformat(),
        "tags": []
    }


def update_post(id: str, title: str = None, content: str = None) -> Optional[Dict]:
    # Simplified
    return {"id": id, "title": title, "content": content}


def delete_post(id: str) -> bool:
    return True


def demo_schema():
    print("--- GraphQL Schema ---")

    schema = create_blog_schema()
    print(f"Schema created")
    print(f"Query type: {schema.query.name}")
    print(f"Mutation type: {schema.mutation.name if schema.mutation else None}")
    print(f"Types: {list(schema._type_map.keys())}")

    # Print query fields
    query = schema.query
    print(f"\nQuery fields:")
    for name, field in query.fields.items():
        print(f"  {name}: {field.type.name if hasattr(field.type, 'name') else field.type}")


def demo_execution():
    print("\n--- Query Execution ---")

    schema = create_blog_schema()

    # Example queries
    queries = [
        """
        query {
            post(id: "1") {
                id
                title
                content
                author {
                    name
                }
            }
        }
        """,
        """
        query {
            posts(limit: 2) {
                id
                title
                author {
                    name
                }
            }
        }
        """,
        """
        mutation {
            createPost(title: "New Post", content: "Content", authorId: "1") {
                id
                title
            }
        }
        """
    ]

    for i, query in enumerate(queries):
        print(f"\nQuery {i+1}:")
        print(query.strip())
        print("Result: [Execution would happen here]")


def demo_introspection():
    print("\n--- Schema Introspection ---")

    schema = create_blog_schema()

    # Introspection query
    introspection = """
    query {
        __schema {
            types {
                name
                kind
                fields {
                    name
                    type {
                        name
                        kind
                    }
                }
            }
        }
    """
    """
    print("Introspection query:")
    print(introspection.strip())
    print("\nResult would show all types, fields, and their types")


def demo_mutations():
    print("\n--- Mutations ---")

    mutations = [
        """
        mutation {
            createPost(title: "New Post", content: "Content here", authorId: "1") {
                id
                title
                publishedAt
            }
        }
        """,
        """
        mutation {
            updatePost(id: "1", title: "Updated Title") {
                id
                title
            }
        }
        """,
        """
        mutation {
            deletePost(id: "1") {
                success
            }
        }
        """
    ]

    for i, mutation in enumerate(mutations):
        print(f"\nMutation {i+1}:")
        print(mutation.strip())


def demo_arguments():
    print("\n--- Arguments and Variables ---")

    query = """
    query GetPosts($limit: Int, $offset: Int, $tag: String) {
        posts(limit: $limit, offset: $offset) {
            id
            title
            tags
        }
    }
    """

    variables = {
        "limit": 5,
        "offset": 0,
        "tag": "graphql"
    }

    print("Query with variables:")
    print(query.strip())
    print(f"\nVariables: {json.dumps(variables, indent=2)}")


def demo_fragments():
    print("\n--- Fragments ---")

    query = """
    query {
        posts {
            ...PostFields
        }
    }

    fragment PostFields on Post {
        id
        title
        content
        author {
            name
        }
    }
    """

    print("Query with fragments:")
    print(query.strip())


def demo_directives():
    print("\n--- Directives ---")

    query = """
    query GetUser($includeEmail: Boolean!) {
        user(id: "1") {
            name
            email @include(if: $includeEmail)
        }
    }
    """

    print("Query with directives:")
    print(query.strip())

    variables = {"includeEmail": True}
    print(f"Variables: {json.dumps(variables)}")


def main():
    print("=" * 60)
    print("GRAPHQL SERVER FROM SCRATCH")
    print("=" * 60)

    demo_schema()
    demo_execution()
    demo_introspection()
    demo_mutations()
    demo_arguments()
    demo_fragments()
    demo_directives()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try GraphQL (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  schema - show schema")
            print("  query - run query")
            print("  mutate - run mutation")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'schema':
                demo_schema()
            elif cmd == 'query':
                demo_execution()
            elif cmd == 'mutate':
                demo_mutations()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()