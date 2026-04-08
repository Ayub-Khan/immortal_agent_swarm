---
name: documentation
description: |
  Create and maintain technical documentation including READMEs, API docs (OpenAPI), 
  Architecture Decision Records (ADRs), and diagrams as code. Use when: (1) Creating 
  project documentation, (2) Writing API specifications, (3) Documenting architecture 
  decisions, (4) Creating technical diagrams, (5) Maintaining developer documentation, 
  (6) Generating OpenAPI specs.
---


# Documentation

Create comprehensive technical documentation: READMEs, API specs, ADRs, and diagrams as code.

## Overview

This skill provides templates, patterns, and best practices for creating maintainable technical documentation that stays in sync with code.

## Quick Start

### Documentation Types

| Type | Purpose | Location |
|------|---------|----------|
| README | Project overview | Project root |
| API Docs | Endpoint specifications | `/docs/api/` or inline |
| ADR | Architecture decisions | `/docs/adr/` or `/adr/` |
| Diagrams | Visual architecture | `/docs/diagrams/` or inline |
| CONTRIBUTING | Developer guidelines | Project root |
| CHANGELOG | Version history | Project root |

## Templates

### README Template

```markdown
# {Project Name}

{One-line description of what this project does}

## Features

- {Key feature 1}
- {Key feature 2}
- {Key feature 3}

## Quick Start

### Prerequisites

- {dependency 1}
- {dependency 2}

### Installation

\`\`\`bash
{install commands}
\`\`\`

### Usage

\`\`\`bash
{usage example}
\`\`\`

## Documentation

- [API Documentation](docs/api/)
- [Architecture](docs/architecture/)
- [Contributing](CONTRIBUTING.md)

## Project Structure

\`\`\`
{tree output or description}
\`\`\`

## License

{License information}
```

### API Documentation (OpenAPI 3.0)

```yaml
openapi: 3.0.0
info:
  title: {API Name}
  version: 1.0.0
  description: {API description}
  contact:
    name: {Team/Person}
    email: {email}

servers:
  - url: {base_url}
    description: {environment}

paths:
  /{resource}:
    get:
      summary: {short description}
      description: {detailed description}
      tags:
        - {tag}
      parameters:
        - name: {param}
          in: query
          schema:
            type: string
          description: {param description}
      responses:
        '200':
          description: Success
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/{Model}'
        '400':
          description: Bad Request
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'

components:
  schemas:
    {Model}:
      type: object
      required:
        - {field}
      properties:
        {field}:
          type: string
          description: {field description}
          example: {example value}
    Error:
      type: object
      properties:
        code:
          type: string
        message:
          type: string
```

### Architecture Decision Record (ADR)

```markdown
# ADR-{number}: {Decision Title}

## Status

- Proposed
- Accepted
- Deprecated
- Superseded by [ADR-{number}](ADR-{number}.md)

## Context

{What is the issue that we're seeing that is motivating this decision?}

## Decision

{What is the change that we're proposing or have agreed to implement?}

## Consequences

### Positive
- {Benefit 1}
- {Benefit 2}

### Negative
- {Drawback 1}
- {Drawback 2}

### Neutral
- {Neutral consequence 1}

## Alternatives Considered

### {Alternative 1}
{Description}
- Pros: {list}
- Cons: {list}

### {Alternative 2}
{Description}
- Pros: {list}
- Cons: {list}

## References

- {Link 1}
- {Link 2}
```

## Diagrams as Code

### Mermaid

**Flowchart:**
```mermaid
flowchart TD
    A[Start] --> B{Decision}
    B -->|Yes| C[Action 1]
    B -->|No| D[Action 2]
    C --> E[End]
    D --> E
```

**Sequence Diagram:**
```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant D as Database
    
    C->>A: Request
    A->>D: Query
    D-->>A: Result
    A-->>C: Response
```

**Entity Relationship:**
```mermaid
erDiagram
    USER ||--o{ ORDER : places
    USER {
        string id
        string email
    }
    ORDER {
        string id
        float total
    }
```

**Class Diagram:**
```mermaid
classDiagram
    class User {
        +String id
        +String email
        +login()
    }
    class Order {
        +String id
        +place()
    }
    User "1" --> "*" Order : has
```

**Component Diagram:**
```mermaid
graph TB
    subgraph Frontend
        Web[Web App]
        Mobile[Mobile App]
    end
    
    subgraph Backend
        API[API Gateway]
        Auth[Auth Service]
        Users[User Service]
    end
    
    subgraph Data
        DB[(PostgreSQL)]
        Cache[(Redis)]
    end
    
    Web --> API
    Mobile --> API
    API --> Auth
    API --> Users
    Users --> DB
    Users --> Cache
```

### PlantUML

**Class Diagram:**
```plantuml
@startuml
class User {
  -id: String
  -email: String
  +login(): void
}

class Order {
  -id: String
  -total: Decimal
  +place(): void
}

User "1" --> "*" Order
@enduml
```

**Component Diagram:**
```plantuml
@startuml
!define RECTANGLE class

RECTANGLE Frontend {
  RECTANGLE Web
  RECTANGLE Mobile
}

RECTANGLE Backend {
  RECTANGLE API
  RECTANGLE AuthService
}

RECTANGLE Database {
  RECTANGLE PostgreSQL
}

Frontend --> Backend
Backend --> Database
@enduml
```

## API Documentation Patterns

### Inline Documentation

**Python (FastAPI):**
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    """User model representing a system user."""
    id: int
    email: str
    name: str

@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    """
    Retrieve a user by ID.
    
    Args:
        user_id: The unique identifier of the user
        
    Returns:
        User object if found
        
    Raises:
        HTTPException: If user not found
    """
    pass
```

**JavaScript (JSDoc):**
```javascript
/**
 * User object
 * @typedef {Object} User
 * @property {number} id - User ID
 * @property {string} email - User email
 * @property {string} name - User name
 */

/**
 * Get user by ID
 * @param {number} userId - The user ID
 * @returns {Promise<User>} The user object
 * @throws {Error} If user not found
 */
async function getUser(userId) {
  // Implementation
}
```

### API Endpoint Documentation

```markdown
## {Endpoint Name}

`{METHOD} {path}`

{Short description}

### Authentication

{Required credentials/headers}

### Request

#### Headers
| Name | Type | Required | Description |
|------|------|----------|-------------|
| {header} | {type} | {yes/no} | {description} |

#### Parameters
| Name | Type | Required | Description |
|------|------|----------|-------------|
| {param} | {type} | {yes/no} | {description} |

#### Body
```json
{
  "field": "type",  // description
  "field2": "type"  // description
}
```

### Response

#### Success (200)
```json
{
  "data": { },
  "meta": { }
}
```

#### Error (4xx/5xx)
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable message"
  }
}
```

### Examples

#### Request
```bash
curl -X {METHOD} {base_url}{path} \\
  -H "Authorization: Bearer {token}" \\
  -d '{json body}'
```

#### Response
```json
{example response}
```
```

## Best Practices

### General Documentation

1. **Write for your audience** - Developers need different info than end users
2. **Keep it close to code** - Docs in version control stay in sync
3. **Use consistent terminology** - Define terms once, use consistently
4. **Show, don't just tell** - Include code examples
5. **Document the "why"** - Explain reasoning, not just behavior
6. **Keep it current** - Outdated docs are worse than no docs
7. **Make it discoverable** - Clear organization and navigation

### README Best Practices

1. **Start with what and why** - Before how
2. **Include working examples** - Copy-paste ready
3. **Document prerequisites** - Versions matter
4. **Keep it concise** - Link to detailed docs
5. **Update on major changes** - Version compatibility

### API Documentation Best Practices

1. **Document all endpoints** - Even internal ones
2. **Include request/response examples** - Real data, not placeholders
3. **Document error cases** - Not just happy path
4. **Version your API** - In URL or header
5. **Use standard formats** - OpenAPI, JSON Schema
6. **Test your examples** - Ensure they work
7. **Document rate limits** - And authentication

### ADR Best Practices

1. **One decision per ADR** - Keep focused
2. **Document status clearly** - Proposed/Accepted/Deprecated
3. **Include context** - Why was this decision needed?
4. **List alternatives** - What else was considered?
5. **Document consequences** - Both positive and negative
6. **Number sequentially** - ADR-001, ADR-002, etc.
7. **Review periodically** - Mark superseded decisions

### Diagram Best Practices

1. **Choose right diagram type** - Flowchart vs sequence vs class
2. **Keep it readable** - Not too many elements
3. **Use consistent styling** - Same shapes for same concepts
4. **Include legends** - When using colors/symbols
5. **Generate from code** - Mermaid, PlantUML for version control
6. **Focus on clarity** - Remove unnecessary details
7. **Update with code changes** - Or they become misleading

## Documentation Structure

### Recommended Layout

```
project/
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
└── docs/
    ├── README.md
    ├── api/
    │   ├── README.md
    │   └── openapi.yaml
    ├── architecture/
    │   ├── overview.md
    │   ├── components.md
    │   └── data-flow.md
    ├── adr/
    │   ├── README.md
    │   ├── ADR-001-why-this-framework.md
    │   └── ADR-002-database-choice.md
    ├── guides/
    │   ├── setup.md
    │   ├── deployment.md
    │   └── troubleshooting.md
    └── diagrams/
        ├── system-context.mmd
        └── component-diagram.mmd
```

### Navigation Pattern

Each directory should have a `README.md` that:
- Lists contents
- Provides overview
- Links to sub-sections

```markdown
# {Section Name}

{Overview paragraph}

## Contents

- [Topic 1](topic-1.md) - {one-line description}
- [Topic 2](topic-2.md) - {one-line description}

## Quick Links

- [Back to Docs](../README.md)
- [Architecture](../architecture/)
- [API Reference](../api/)
```

## Tools and Integration

### Documentation Generators

| Tool | Language | Output |
|------|----------|--------|
| Sphinx | Python | HTML/PDF |
| MkDocs | Any | Static site |
| Docusaurus | Any | Static site |
| JSDoc | JavaScript | HTML |
| TypeDoc | TypeScript | HTML |
| Swagger UI | OpenAPI | Interactive |

### Diagram Tools

| Tool | Format | Integration |
|------|--------|-------------|
| Mermaid | Markdown | GitHub, GitLab |
| PlantUML | Text | Most editors |
| D2 | Text | CLI, web |
| Structurizr | Code | Architecture |

### Automation

```yaml
# Example: GitHub Actions for docs
name: Documentation

on:
  push:
    paths:
      - 'docs/**'
      - '**.md'

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build docs
        run: |
          # Build command
      - name: Deploy
        run: |
          # Deploy command
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Docs out of sync | Use inline docs, generate from code |
| Too much detail | Split into multiple pages |
| Hard to navigate | Add table of contents, search |
| Unclear examples | Test examples in CI |
| Outdated ADRs | Review quarterly, mark status |
| Diagram drift | Use code-generated diagrams |

---

*Last updated: 2026-04-09*
