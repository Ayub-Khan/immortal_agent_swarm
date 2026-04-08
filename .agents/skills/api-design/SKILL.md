---
name: api-design
description: |
  Design robust APIs using REST, GraphQL, gRPC, and WebSockets.
  Covers resource modeling, versioning strategies, authentication patterns, rate limiting, and documentation standards.
  Use when designing REST APIs, creating GraphQL schemas, implementing API versioning, setting up authentication, or generating API documentation.
  
  Use when: Designing REST API, Creating GraphQL schema, API versioning strategy, Authentication design, API documentation, Rate limiting implementation, gRPC service definition, WebSocket design.
---


# API Design

Design robust, scalable, and maintainable APIs using REST, GraphQL, gRPC, or WebSockets with best practices for resource modeling, versioning, security, and documentation.

## Overview

This skill provides comprehensive guidance for designing APIs across different paradigms:

| API Type | Best For | Trade-offs |
|----------|----------|------------|
| **REST** | General purpose, caching, simplicity | Over-fetching, multiple round-trips |
| **GraphQL** | Flexible queries, mobile apps, aggregation | Complexity, caching challenges |
| **gRPC** | Internal services, high performance, streaming | Browser support, human readability |
| **WebSocket** | Real-time, bidirectional communication | Connection management, scalability |

## REST API Design

### Resource Modeling

Resources are the core abstraction. Design around nouns, not verbs.

```
✅ GET /users/123          ✅ POST /orders
❌ GET /getUser/123        ❌ POST /createOrder
```

**URL Structure:**
```
/{resource}              # Collection
/{resource}/{id}         # Single resource
/{resource}/{id}/{sub}   # Sub-resource
```

### HTTP Verbs

| Verb | Idempotent | Safe | Usage |
|------|------------|------|-------|
| `GET` | Yes | Yes | Retrieve resource(s) |
| `POST` | No | No | Create new resource |
| `PUT` | Yes | No | Full update (replace) |
| `PATCH` | No | No | Partial update |
| `DELETE` | Yes | No | Remove resource |

### Status Codes

| Code | Meaning | When to Use |
|------|---------|-------------|
| `200 OK` | Success | GET, PUT, PATCH, DELETE success |
| `201 Created` | Resource created | POST success with new resource |
| `204 No Content` | Success, no body | DELETE success, empty response |
| `400 Bad Request` | Client error | Validation failure, malformed JSON |
| `401 Unauthorized` | Auth required | Missing/invalid credentials |
| `403 Forbidden` | No permission | Valid auth, insufficient permissions |
| `404 Not Found` | Resource missing | Resource doesn't exist |
| `409 Conflict` | State conflict | Duplicate entry, version conflict |
| `422 Unprocessable` | Semantic errors | Valid JSON, invalid business logic |
| `429 Too Many Requests` | Rate limited | Exceeded rate limit |
| `500 Server Error` | Internal error | Unexpected server failure |

### Response Envelope

Consistent response structure:

```json
{
  "data": { ... },           // Resource(s) or null
  "meta": {                  // Metadata
    "page": 1,
    "per_page": 20,
    "total": 100,
    "total_pages": 5
  },
  "links": {                 // HATEOAS (optional)
    "self": "/api/v1/users/123",
    "next": "/api/v1/users/124",
    "related": "/api/v1/users/123/orders"
  }
}
```

Error response structure:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Request validation failed",
    "details": [
      { "field": "email", "message": "Invalid email format" }
    ]
  }
}
```

### Pagination

**Cursor-based** (preferred for real-time):
```
GET /users?cursor=eyJpZCI6MTIzfQ&limit=20
```

**Offset-based** (simpler, good for static data):
```
GET /users?page=2&per_page=20
```

**Keyset pagination** (best performance):
```
GET /users?after_id=123&limit=20
```

### Filtering, Sorting, Searching

```
GET /users?role=admin&status=active
GET /users?sort=-created_at,name      # - for descending
GET /users?q=john&fields=name,email   # field selection
GET /users?include=orders,profile     # eager loading
```

## API Versioning

### URL Path Versioning (Recommended)

```
/api/v1/users
/api/v2/users
```

Pros: Simple, cache-friendly, explicit
Cons: URL changes with versions

### Header Versioning

```
Accept: application/vnd.api+json;version=2
API-Version: 2
```

Pros: Clean URLs
Cons: Harder to debug, caching issues

### Versioning Strategy

1. **Semantic Versioning** for APIs:
   - Major: Breaking changes (v1 → v2)
   - Minor: New features, backward compatible
   - Patch: Bug fixes

2. **Deprecation Policy:**
   - Announce deprecations 6-12 months in advance
   - Include `Deprecation` and `Sunset` headers
   - Maintain at least one previous version

## Authentication & Authorization

### JWT (JSON Web Tokens)

```http
Authorization: Bearer <jwt_token>
```

**Token Structure:**
```json
{
  "header": { "alg": "RS256", "typ": "JWT" },
  "payload": {
    "sub": "user_id",
    "iss": "auth-service",
    "aud": "api",
    "exp": 1234567890,
    "scope": "read write"
  },
  "signature": "..."
}
```

**Best Practices:**
- Use short-lived access tokens (15 min)
- Use refresh tokens for rotation
- Store in httpOnly cookies (web) or secure storage (mobile)
- Validate `exp`, `nbf`, `iss`, `aud`

### OAuth 2.0 / OIDC

Flows by use case:

| Flow | Use Case |
|------|----------|
| Authorization Code | Web apps with backend |
| PKCE | SPAs, mobile apps |
| Client Credentials | Service-to-service |
| Device Code | Input-constrained devices |

### API Keys

For internal services or simple integrations:

```http
X-API-Key: <key>
```

**Guidelines:**
- Use separate keys per environment
- Support key rotation
- Include rate limits per key
- Log key usage for auditing

## Rate Limiting

### Strategies

| Strategy | Use Case | Implementation |
|----------|----------|----------------|
| Fixed Window | Simple limits | Counter per time window |
| Sliding Window | Smooth limiting | Redis sorted sets |
| Token Bucket | Burst handling | Tokens refill over time |
| Leaky Bucket | Constant rate | Queue-based processing |

### Headers

```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
X-RateLimit-Reset: 1640995200
X-RateLimit-Retry-After: 60
```

**Response when limit exceeded:**
```http
HTTP/1.1 429 Too Many Requests
Retry-After: 60

{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Rate limit exceeded. Retry after 60 seconds."
  }
}
```

## GraphQL Design

### Schema Design

```graphql
type User {
  id: ID!
  email: String!
  name: String
  posts: [Post!]! @hasMany
  createdAt: DateTime!
}

type Post {
  id: ID!
  title: String!
  content: String
  author: User! @belongsTo
  status: PostStatus!
}

enum PostStatus {
  DRAFT
  PUBLISHED
  ARCHIVED
}

type Query {
  user(id: ID!): User
  users(
    first: Int = 20
    after: String
    filter: UserFilter
  ): UserConnection!
}

type Mutation {
  createUser(input: CreateUserInput!): CreateUserPayload!
  updateUser(id: ID!, input: UpdateUserInput!): UpdateUserPayload!
}
```

### Pagination (Relay Spec)

```graphql
type UserConnection {
  edges: [UserEdge!]!
  pageInfo: PageInfo!
  totalCount: Int!
}

type UserEdge {
  node: User!
  cursor: String!
}

type PageInfo {
  hasNextPage: Boolean!
  hasPreviousPage: Boolean!
  startCursor: String
  endCursor: String
}
```

### Mutations

**Input Object Pattern:**
```graphql
input CreateUserInput {
  email: String!
  name: String
  password: String!
}

type CreateUserPayload {
  user: User
  errors: [ValidationError!]
}
```

### N+1 Problem & DataLoader

Use DataLoader for batching:

```javascript
const userLoader = new DataLoader(async (userIds) => {
  const users = await db.users.findMany({
    where: { id: { in: userIds } }
  });
  return userIds.map(id => users.find(u => u.id === id));
});

// In resolver
const user = await userLoader.load(post.userId);
```

## gRPC Design

### Service Definition

```protobuf
syntax = "proto3";
package userservice.v1;

service UserService {
  rpc GetUser(GetUserRequest) returns (User);
  rpc ListUsers(ListUsersRequest) returns (ListUsersResponse);
  rpc CreateUser(CreateUserRequest) returns (User);
  rpc UpdateUser(UpdateUserRequest) returns (User);
  rpc DeleteUser(DeleteUserRequest) returns (google.protobuf.Empty);
  
  // Streaming
  rpc StreamUsers(StreamUsersRequest) returns (stream User);
}

message User {
  string id = 1;
  string email = 2;
  string name = 3;
  google.protobuf.Timestamp created_at = 4;
}

message GetUserRequest {
  string id = 1;
}

message ListUsersRequest {
  int32 page_size = 1;
  string page_token = 2;
}
```

### Status Codes

| gRPC Code | HTTP Equivalent | Usage |
|-----------|-----------------|-------|
| `OK` | 200 | Success |
| `INVALID_ARGUMENT` | 400 | Bad request |
| `UNAUTHENTICATED` | 401 | Missing credentials |
| `PERMISSION_DENIED` | 403 | Insufficient permissions |
| `NOT_FOUND` | 404 | Resource not found |
| `ALREADY_EXISTS` | 409 | Duplicate resource |
| `RESOURCE_EXHAUSTED` | 429 | Rate limited |
| `INTERNAL` | 500 | Server error |

## WebSocket Design

### Connection Management

```javascript
// Authentication on connection
ws.on('connection', (socket, req) => {
  const token = req.headers['authorization'];
  const user = verifyToken(token);
  socket.userId = user.id;
});

// Message protocol
{
  "type": "subscribe",
  "channel": "orders:123",
  "id": "msg-1"
}

{
  "type": "ack",
  "id": "msg-1",
  "channel": "orders:123"
}
```

### Message Types

| Type | Direction | Purpose |
|------|-----------|---------|
| `subscribe` | C→S | Subscribe to channel |
| `unsubscribe` | C→S | Unsubscribe from channel |
| `publish` | C→S | Send message to channel |
| `ack` | S→C | Acknowledge receipt |
| `error` | S→C | Error notification |
| `event` | S→C | Server-initiated event |

## API Documentation

### OpenAPI 3.0

```yaml
openapi: 3.0.0
info:
  title: User API
  version: 1.0.0
paths:
  /users:
    get:
      summary: List users
      parameters:
        - name: page
          in: query
          schema: { type: integer, default: 1 }
      responses:
        200:
          description: List of users
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UserList'
    post:
      summary: Create user
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateUserRequest'
      responses:
        201:
          description: User created
components:
  schemas:
    User:
      type: object
      properties:
        id: { type: string, format: uuid }
        email: { type: string, format: email }
        name: { type: string }
```

### Documentation Checklist

- [ ] Authentication requirements
- [ ] All endpoints with methods
- [ ] Request/response schemas
- [ ] Error responses
- [ ] Rate limits
- [ ] Example requests/responses
- [ ] Changelog/version history

## Security Best Practices

### Input Validation

- Validate all inputs (path, query, body, headers)
- Use strict schemas (JSON Schema, protobuf, etc.)
- Sanitize user input to prevent injection
- Validate content types

### Transport Security

- Enforce HTTPS in production
- Use TLS 1.2 minimum
- Implement certificate pinning (mobile)
- Set secure CORS headers

### Common Vulnerabilities

| Vulnerability | Prevention |
|---------------|------------|
| SQL Injection | Parameterized queries, ORM |
| XSS | Output encoding, CSP headers |
| CSRF | CSRF tokens, SameSite cookies |
| BOLA | Validate resource ownership |
| Mass Assignment | Whitelist allowed fields |

## Quick Reference

### REST Endpoint Template

```yaml
Endpoint: GET /api/v1/{resource}
Auth: Bearer token required
Query Params:
  page: integer (default: 1)
  per_page: integer (default: 20, max: 100)
  sort: string (e.g., "-created_at,name")
  filter[field]: string
Response 200:
  data: array
  meta: { page, per_page, total, total_pages }
```

### GraphQL Query Template

```graphql
query GetUsers($first: Int, $after: String) {
  users(first: $first, after: $after) {
    edges {
      node {
        id
        name
        email
      }
      cursor
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
```

---

*Last updated: 2026-04-08*
