# Program 113: GraphQL Server from Scratch

## Problem
Implement a GraphQL server from scratch with schema parsing, query execution, and type system.

## Approach
**GraphQL Server**: Implements core GraphQL specification.
- Type system (Scalar, Object, Interface, Union, Enum, Input)
- Schema definition with Query, Mutation, Subscription
- Query parsing and execution
- Resolver system
- Introspection support
- Fragments, directives, variables

## How to Run
```bash
python 12-web-and-networking/113-graphql-server/main.py
```

## Sample Output
```
=== GRAPHQL SERVER FROM SCRATCH ===

--- GraphQL Schema ---
Schema created
Query type: Query
Mutation type: Mutation
Types: ['Query', 'Mutation', 'Post', 'User', 'String', 'Int', 'Boolean', 'ID']
```

## Try It Yourself
1. Implement GraphQL subscriptions
2. Add DataLoader for batching
3. Implement persisted queries
4. Add Apollo Federation support