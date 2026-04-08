---
name: backend-development
description: |
  Backend development expertise for Python (Django/FastAPI), Node.js (Express/NestJS), 
  and Go. Covers API design, databases, auth, performance, and security.
---
# Backend Development Skill

---

## Table of Contents

1. [API Design](#api-design)
2. [Database Design](#database-design)
3. [Authentication & Authorization](#authentication--authorization)
4. [Performance Optimization](#performance-optimization)
5. [Security Best Practices](#security-best-practices)
6. [Language-Specific Patterns](#language-specific-patterns)

---

## API Design

### REST Principles

#### URL Structure
```
GET    /api/v1/resources          # List (paginated)
GET    /api/v1/resources/:id      # Retrieve
POST   /api/v1/resources          # Create
PUT    /api/v1/resources/:id      # Full update
PATCH  /api/v1/resources/:id      # Partial update
DELETE /api/v1/resources/:id      # Delete
```

#### HTTP Status Codes
| Code | Usage |
|------|-------|
| 200 | OK - GET, PUT, PATCH success |
| 201 | Created - POST success |
| 204 | No Content - DELETE success |
| 400 | Bad Request - validation error |
| 401 | Unauthorized - auth required |
| 403 | Forbidden - no permission |
| 404 | Not Found - resource doesn't exist |
| 409 | Conflict - duplicate/resource locked |
| 422 | Unprocessable Entity - semantic errors |
| 429 | Too Many Requests - rate limited |
| 500 | Internal Server Error |

#### Response Structure
```json
{
  "data": { ... },
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 100,
    "total_pages": 5
  },
  "links": {
    "self": "/api/v1/resources?page=1",
    "next": "/api/v1/resources?page=2",
    "prev": null
  }
}
```

#### Error Response Structure
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Request validation failed",
    "details": [
      { "field": "email", "message": "Invalid email format" },
      { "field": "age", "message": "Must be at least 18" }
    ]
  }
}
```

### API Versioning

**URL Path Versioning (Recommended)**
```
/api/v1/users
/api/v2/users
```

**Header Versioning**
```
Accept: application/vnd.api+json;version=2
API-Version: 2
```

**Version Deprecation Strategy**
1. New version released → Old version marked deprecated
2. Deprecation headers: `Deprecation: true`, `Sunset: <date>`
3. Migration guide published
4. Minimum 6-12 months before removal

### Pagination

**Offset-Based (Standard)**
```
GET /api/v1/users?page=1&per_page=20
```

**Cursor-Based (For Large Datasets)**
```
GET /api/v1/users?cursor=eyJpZCI6MTAwfQ&limit=20
```

### Filtering & Sorting

**Filtering**
```
GET /api/v1/users?status=active&role=admin
GET /api/v1/users?created_after=2024-01-01
GET /api/v1/users?name__contains=john
GET /api/v1/users?age__gte=18&age__lte=65
```

**Sorting**
```
GET /api/v1/users?sort=-created_at,name  # - = descending
```

---

## Database Design

### Schema Design Principles

1. **Normalization**: 3NF for transactional data, denormalize for read-heavy
2. **Primary Keys**: Use auto-increment integers or UUIDs
3. **Foreign Keys**: Always with proper ON DELETE actions
4. **Indexes**: On foreign keys, search fields, and sort columns
5. **Constraints**: NOT NULL defaults, CHECK constraints, UNIQUE

### Common Patterns

**Soft Deletes**
```sql
ALTER TABLE users ADD COLUMN deleted_at TIMESTAMP NULL;
-- Filter: WHERE deleted_at IS NULL
```

**Audit Trail**
```sql
ALTER TABLE users ADD COLUMN created_at TIMESTAMP DEFAULT NOW();
ALTER TABLE users ADD COLUMN updated_at TIMESTAMP DEFAULT NOW();
ALTER TABLE users ADD COLUMN created_by INT REFERENCES users(id);
ALTER TABLE users ADD COLUMN updated_by INT REFERENCES users(id);
```

**Multi-tenancy**
```sql
-- Row-level security with tenant_id
ALTER TABLE orders ADD COLUMN tenant_id INT NOT NULL;
CREATE INDEX idx_orders_tenant ON orders(tenant_id);
```

### Indexing Strategy

**Always Index**
- Primary keys (automatic)
- Foreign keys
- Columns in WHERE clauses
- Columns in JOIN conditions
- Columns in ORDER BY

**Consider Partial Indexes**
```sql
CREATE INDEX idx_active_users ON users(created_at) WHERE status = 'active';
```

**Composite Index Ordering**
```sql
-- Equality first, then range
CREATE INDEX idx_users ON users(tenant_id, status, created_at);
```

### Query Optimization

**N+1 Problem Prevention**
```python
# Django - use select_related (FK) and prefetch_related (M2M)
User.objects.select_related('profile').prefetch_related('orders')

# SQLAlchemy - use joinedload
session.query(User).options(joinedload(User.profile))
```

**EXPLAIN ANALYZE**
```sql
EXPLAIN ANALYZE SELECT * FROM users WHERE email = 'test@example.com';
```

### Migration Best Practices

1. **Always reversible** - Provide down() migration
2. **Idempotent** - Check if change already applied
3. **Small and focused** - One logical change per migration
4. **Test on copy of production data** - Before deployment
5. **Run outside transactions** - For large tables (if supported)

---

## Authentication & Authorization

### Authentication Methods

#### JWT (JSON Web Tokens)
```python
# Python / Django + djangorestframework-simplejwt
from rest_framework_simplejwt.tokens import RefreshToken

# Token lifetimes (security vs UX balance)
ACCESS_TOKEN_LIFETIME = timedelta(minutes=60)
REFRESH_TOKEN_LIFETIME = timedelta(days=7)
ROTATE_REFRESH_TOKENS = True
BLACKLIST_AFTER_ROTATION = True
```

**JWT Structure**
```json
// Header
{ "alg": "HS256", "typ": "JWT" }

// Payload
{
  "sub": "user123",
  "iat": 1704067200,
  "exp": 1706672000,
  "scope": "read write"
}
```

#### OAuth2 / OpenID Connect
```
+--------+                               +---------------+
|        |--(1)- Authorization Request ->|   Resource    |
|        |                               |     Owner     |
|        |<-(2)-- Authorization Grant ---|               |
|        |                               +---------------+
|        |
|        |                               +---------------+
|        |--(3)-- Authorization Grant -->| Authorization |
| Client |                               |     Server    |
|        |<-(4)----- Access Token -------|               |
|        |                               +---------------+
|        |
|        |                               +---------------+
|        |--(5)----- Access Token ------>|    Resource   |
|        |                               |     Server    |
|        |<-(6)--- Protected Resource ---|               |
+--------+                               +---------------+
```

#### Session-Based Auth
```python
# Django default - server-side sessions
SESSION_COOKIE_SECURE = True      # HTTPS only
SESSION_COOKIE_HTTPONLY = True    # No JS access
SESSION_COOKIE_SAMESITE = 'Lax'   # CSRF protection
SESSION_COOKIE_AGE = 1209600      # 2 weeks
```

#### API Keys
```python
# For service-to-service auth
X-API-Key: sk_live_xxxxxxxxxxxxx

# Storage: Hashed with bcrypt/scrypt
# Rotation: Support multiple active keys
# Scope: Restrict to specific endpoints
```

### Authorization Patterns

#### RBAC (Role-Based Access Control)
```python
roles = {
    'admin': ['user:read', 'user:write', 'user:delete', 'billing:all'],
    'manager': ['user:read', 'user:write', 'billing:read'],
    'user': ['user:read:self', 'billing:read:self']
}
```

#### ABAC (Attribute-Based Access Control)
```python
# Policy example
allow if:
  user.department == resource.department
  AND user.level >= resource.sensitivity_level
  AND time.now() between resource.access_hours
```

#### Permission Enforcement
```python
# Decorator pattern
@require_permissions(['order:write'])
def create_order(request):
    ...

# Middleware pattern (all routes)
class PermissionMiddleware:
    def process_request(self, request):
        required = getattr(request.resolver_match, 'permissions', [])
        if not request.user.has_permissions(required):
            raise PermissionDenied()
```

### Security Headers for Auth
```
Authorization: Bearer <token>
X-Request-ID: <uuid>              # For tracing
X-Client-Version: 1.2.3          # API versioning
```

---

## Performance Optimization

### Caching Strategy

**Cache Layers**
```
1. Browser Cache (Client-side)
2. CDN Cache (Edge)
3. Application Cache (Redis/Memcached)
4. Database Cache (Query cache)
```

**Cache Patterns**
```python
# Cache-Aside (Lazy Loading)
def get_user(user_id):
    user = cache.get(f"user:{user_id}")
    if not user:
        user = db.query(User).get(user_id)
        cache.set(f"user:{user_id}", user, ttl=3600)
    return user

# Write-Through
def update_user(user_id, data):
    user = db.query(User).get(user_id)
    user.update(data)
    db.commit()
    cache.set(f"user:{user_id}", user, ttl=3600)

# Cache Invalidation Strategies
- TTL (Time To Live) - Simple, eventual consistency
- Event-driven - Invalidate on write, strong consistency
- Versioning - cache_key_v1, cache_key_v2
```

**Cache Key Naming**
```
{app}:{entity}:{id}:{version}
user:profile:123:v2
```

### Database Connection Pooling

```python
# Django
DATABASES = {
    'default': {
        'CONN_MAX_AGE': 600,  # 10 minutes
        'OPTIONS': {
            'MAX_CONNS': 20,
            'MIN_CONNS': 5,
        }
    }
}

# SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,      # Verify connections
    pool_recycle=3600        # Recycle after 1 hour
)
```

### Async Processing

**When to Use Async**
- I/O bound operations (DB, HTTP calls)
- High concurrency requirements
- Real-time features

**Task Queues**
```python
# Celery (Python)
@app.task
def send_email(user_id, template):
    user = User.objects.get(id=user_id)
    email.send(user.email, template)

# Trigger
send_email.delay(user_id, 'welcome')
```

### Database Query Optimization

**SELECT Only Needed Columns**
```python
# Bad
User.objects.all()  # SELECT *

# Good
User.objects.only('id', 'email', 'name')
```

**Bulk Operations**
```python
# Bad - N queries
for user in users:
    user.save()

# Good - 1 query
User.objects.bulk_update(users, ['status'])
```

**Pagination at DB Level**
```python
# Bad - Load all into memory
users = User.objects.all()[start:end]

# Good - LIMIT/OFFSET at DB
users = User.objects.all()[start:end]  # Django slice
```

---

## Security Best Practices

### Input Validation

**Server-Side Always**
```python
# Don't trust client validation
class UserCreateSchema(BaseModel):
    email: EmailStr
    age: int = Field(ge=18, le=120)
    role: Literal['user', 'admin']
```

**Parameterized Queries**
```python
# NEVER DO THIS
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")

# ALWAYS DO THIS
cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
```

**SQL Injection Prevention**
- Use ORM query builders
- Parameterized queries
- Input sanitization
- Least privilege DB user

### XSS Prevention

```python
# Auto-escaping in templates
{{ user_input }}  # Escaped by default

# For trusted HTML
{{ html_content|safe }}  # Only if explicitly trusted

# Content Security Policy
Content-Security-Policy: default-src 'self'; script-src 'self' 'nonce-{random}'
```

### CSRF Protection

```python
# Django - enabled by default
MIDDLEWARE = [
    'django.middleware.csrf.CsrfViewMiddleware',
]

# For AJAX requests
headers: {
    'X-CSRFToken': getCookie('csrftoken')
}

# For stateless APIs
# Use JWT or API keys instead
```

### Secrets Management

**Environment Variables**
```bash
# .env file (never commit)
DATABASE_URL=postgres://user:pass@host/db
SECRET_KEY=your-secret-key
AWS_ACCESS_KEY_ID=xxx
AWS_SECRET_ACCESS_KEY=xxx
```

**Secrets Rotation**
```python
# Support multiple keys for zero-downtime rotation
SECRET_KEYS = [
    os.getenv('SECRET_KEY'),           # Current
    os.getenv('SECRET_KEY_PREVIOUS'),  # Previous (still valid)
]
```

**Never Commit Secrets**
```gitignore
.env
.env.local
*.pem
secrets.yaml
```

### Rate Limiting

```python
# Redis-based rate limiting
def rate_limit(key: str, limit: int, window: int):
    current = redis.incr(key)
    if current == 1:
        redis.expire(key, window)
    return current <= limit

# Decorator
@rate_limit(limit=100, window=60)  # 100 req/min
def api_endpoint(request):
    ...
```

### Security Headers

```python
# Add to all responses
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
X-XSS-Protection: 1; mode=block
Strict-Transport-Security: max-age=31536000; includeSubDomains
Content-Security-Policy: default-src 'self'
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: geolocation=(), microphone=()
```

---

## Language-Specific Patterns

### Python

#### Django
```python
# settings.py - Security
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Models
class User(AbstractUser):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['created_at']),
        ]

# Views
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Tenant isolation
        return self.queryset.filter(tenant=self.request.tenant)
```

#### FastAPI
```python
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer
from pydantic import BaseModel

app = FastAPI()
security = HTTPBearer()

# Dependency injection
async def get_current_user(token: str = Depends(security)):
    user = verify_token(token.credentials)
    if not user:
        raise HTTPException(status_code=401)
    return user

@app.get("/users/me")
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user

# Background tasks
@app.post("/send-notification")
async def send_notification(
    background_tasks: BackgroundTasks,
    user_id: int
):
    background_tasks.add_task(actual_send, user_id)
    return {"message": "Notification queued"}
```

#### SQLAlchemy
```python
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.sql import func

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    
    __table_args__ = (
        Index('ix_users_email', 'email'),
    )

# Session management
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### Node.js

#### Express
```javascript
const express = require('express');
const helmet = require('helmet');
const rateLimit = require('express-rate-limit');

const app = express();

// Security middleware
app.use(helmet());
app.use(express.json({ limit: '10mb' }));

// Rate limiting
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100 // limit each IP to 100 requests per windowMs
});
app.use('/api/', limiter);

// Async error handling
app.get('/users/:id', async (req, res, next) => {
  try {
    const user = await User.findById(req.params.id);
    if (!user) return res.status(404).json({ error: 'Not found' });
    res.json(user);
  } catch (err) {
    next(err);
  }
});

// Global error handler
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ 
    error: process.env.NODE_ENV === 'production' 
      ? 'Internal server error' 
      : err.message 
  });
});
```

#### NestJS
```typescript
// Controller
@Controller('users')
@UseGuards(JwtAuthGuard)
export class UsersController {
  constructor(private readonly usersService: UsersService) {}

  @Get()
  @UsePipes(new ValidationPipe({ transform: true }))
  async findAll(@Query() query: FindUsersDto): Promise<User[]> {
    return this.usersService.findAll(query);
  }

  @Get(':id')
  @UseInterceptors(CacheInterceptor)  // Auto-cache
  async findOne(@Param('id', ParseIntPipe) id: number): Promise<User> {
    return this.usersService.findOne(id);
  }
}

// Service with repository pattern
@Injectable()
export class UsersService {
  constructor(
    @InjectRepository(User)
    private usersRepository: Repository<User>,
  ) {}

  async findAll(query: FindUsersDto): Promise<[User[], number]> {
    return this.usersRepository.findAndCount({
      where: { status: query.status },
      skip: query.offset,
      take: query.limit,
      order: { createdAt: 'DESC' },
    });
  }
}
```

#### TypeORM
```typescript
import { Entity, PrimaryGeneratedColumn, Column, Index, CreateDateColumn } from 'typeorm';

@Entity()
@Index(['email'])
@Index(['tenantId', 'status'])
export class User {
  @PrimaryGeneratedColumn('uuid')
  id: string;

  @Column({ unique: true, length: 255 })
  email: string;

  @Column({ type: 'enum', enum: UserStatus, default: UserStatus.ACTIVE })
  status: UserStatus;

  @Column({ name: 'tenant_id' })
  tenantId: string;

  @CreateDateColumn({ name: 'created_at' })
  createdAt: Date;
}
```

### Go

#### Gin
```go
package main

import (
    "net/http"
    "time"
    
    "github.com/gin-gonic/gin"
    "github.com/gin-contrib/cors"
    "github.com/gin-contrib/ratelimit"
)

func main() {
    r := gin.Default()
    
    // CORS
    r.Use(cors.Default())
    
    // Rate limiting
    r.Use(ratelimit.NewRateLimiter(
        rate.Every(time.Minute),
        100,  // requests per minute
    ))
    
    // Routes
    api := r.Group("/api/v1")
    api.Use(authMiddleware())
    {
        api.GET("/users", getUsers)
        api.GET("/users/:id", getUser)
        api.POST("/users", createUser)
    }
    
    r.Run(":8080")
}

// Handler
func getUser(c *gin.Context) {
    id := c.Param("id")
    
    user, err := userService.GetByID(c.Request.Context(), id)
    if err != nil {
        if errors.Is(err, ErrNotFound) {
            c.JSON(http.StatusNotFound, gin.H{"error": "User not found"})
            return
        }
        c.JSON(http.StatusInternalServerError, gin.H{"error": err.Error()})
        return
    }
    
    c.JSON(http.StatusOK, user)
}
```

#### GORM
```go
package models

import (
    "gorm.io/gorm"
    "gorm.io/driver/postgres"
)

type User struct {
    ID        uint           `gorm:"primaryKey"`
    Email     string         `gorm:"uniqueIndex;size:255;not null"`
    Status    string         `gorm:"index;default:'active'"`
    TenantID  uint           `gorm:"index:idx_tenant_status,priority:1"`
    CreatedAt time.Time
    UpdatedAt time.Time
    DeletedAt gorm.DeletedAt `gorm:"index"`  // Soft delete
}

// Hooks
func (u *User) BeforeCreate(tx *gorm.DB) error {
    u.Email = strings.ToLower(u.Email)
    return nil
}

// Usage
func GetUsersByTenant(db *gorm.DB, tenantID uint) ([]User, error) {
    var users []User
    result := db.Where("tenant_id = ?", tenantID).
        Order("created_at DESC").
        Find(&users)
    return users, result.Error
}
```

#### Echo
```go
package main

import (
    "github.com/labstack/echo/v4"
    "github.com/labstack/echo/v4/middleware"
)

func main() {
    e := echo.New()
    
    // Middleware
    e.Use(middleware.Logger())
    e.Use(middleware.Recover())
    e.Use(middleware.CSRF())
    e.Use(middleware.Secure())
    e.Use(middleware.BodyLimit("10M"))
    
    // JWT auth
    e.Use(middleware.JWTWithConfig(middleware.JWTConfig{
        SigningKey: []byte("secret"),
        Skipper: func(c echo.Context) bool {
            // Skip auth for public routes
            return c.Path() == "/login"
        },
    }))
    
    // Custom validator
    e.Validator = &CustomValidator{validator: validator.New()}
    
    e.POST("/users", createUser)
    e.Start(":8080")
}

// Handler with validation
type UserCreateRequest struct {
    Email string `json:"email" validate:"required,email"`
    Age   int    `json:"age" validate:"gte=18,lte=120"`
}

func createUser(c echo.Context) error {
    req := new(UserCreateRequest)
    if err := c.Bind(req); err != nil {
        return err
    }
    if err := c.Validate(req); err != nil {
        return echo.NewHTTPError(http.StatusBadRequest, err.Error())
    }
    
    // Create user...
    return c.JSON(http.StatusCreated, user)
}
```

---

## Django REST Framework Anti-Patterns

### 1. SerializerMethodField on Writable Attributes
**Problem:** `SerializerMethodField` is read-only by DRF design. Declaring it for a model field the client sends in POST/PATCH silently discards the input, creating data-loss defects that are invisible until read-back.

**Detection:**
- Scan serializer fields for `SerializerMethodField`.
- Check if the same attribute name exists as a writable model field.
- If both are true, the field must be a concrete `CharField` / `IntegerField` / etc. with explicit validation.

**Fix:** Replace `SerializerMethodField` with the concrete type. Move computed display logic to `to_representation()` if needed.

### 2. Universal Field Validators on Typed Models
**Problem:** A `CharField(required=True, allow_blank=False)` on a model with `type=TEXT|FILE|IMAGE` enforces the strictest rule across all types. A FILE message with `content=""` (S3 key placeholder) will fail validation even though empty content is correct for that type.

**Detection:**
- Identify model fields that have type/category variants.
- Check if the serializer applies blanket validators that may conflict with one variant.
- Verify whether `validate()` or per-type validators handle the distinction.

**Fix:** Remove restrictive validators from the field declaration. Add type-aware checks in `validate()` or use `serializers.DictField`/`JSONField` for variant payloads.

### 3. Annotated Field Gap on Create/Update Responses
**Problem:** Queryset annotations like `replies_count = Count("replies")` appear in `list()` and `retrieve()` but are absent on freshly created instances. The serializer's `read_only` field renders `null` in the 201 response, breaking client state expectations.

**Detection:**
- Compare the serializer's `read_only` fields against fields the model does not store natively.
- Check `create()` and `update()` methods: do they set the annotated field on the instance before returning `Response(serializer(instance).data)`?
- Check WebSocket/consumers that broadcast created objects: same parity requirement applies.

**Fix:** Set sensible defaults on the instance before serialization:
```python
instance.replies_count = 0
return Response(self.get_serializer(instance).data, status=201)
```

### 4. get_queryset() Scope Drift Affecting get_object()
**Problem:** Adding a filter to `get_queryset()` (e.g., `.filter(is_deleted=False)`) automatically narrows `retrieve`, `update`, `partial_update`, and `destroy` because DRF's `get_object()` calls `self.get_queryset()`.

**Detection:**
- Review `get_queryset()` changes for filters, annotations, or ordering.
- Ask: "Should a detail action on this object 404 if it falls outside the list queryset?"
- Check `get_object()` overrides: are they intentionally bypassing `get_queryset()`?

**Fix:** If detail scope must differ from list scope, override `get_object()` with an unfiltered queryset or a separate repository method.

---

## Quick Reference

### Response Time Targets
| Operation | Target |
|-----------|--------|
| Simple read | < 50ms |
| Complex query | < 200ms |
| Write operation | < 100ms |
| File upload | < 5s |
| Batch process | < 30s |

### Database Query Limits
| Table Size | Query Limit |
|------------|-------------|
| < 10K rows | No limit needed |
| 10K - 1M | LIMIT 1000 |
| > 1M | Cursor-based pagination |

### Security Checklist
- [ ] Input validation on all endpoints
- [ ] Parameterized queries (no SQL injection)
- [ ] Output encoding (XSS prevention)
- [ ] Authentication on all non-public routes
- [ ] Authorization checks for sensitive operations
- [ ] Rate limiting enabled
- [ ] Security headers set
- [ ] HTTPS only (no mixed content)
- [ ] Secrets in environment variables
- [ ] Logging for security events
- [ ] Error messages don't leak internals
