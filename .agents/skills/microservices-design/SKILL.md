---
name: microservices-design
description: |
  Design and implement microservices architectures.
  Covers service decomposition strategies, inter-service communication patterns (sync/async), service discovery, API gateway patterns, Saga patterns for distributed transactions, and event sourcing.
  Use when decomposing monoliths, designing service boundaries, implementing service-to-service communication, setting up service discovery, configuring API gateways, handling distributed transactions, or implementing event-driven architectures.
---


# Microservices Design

Guide for designing scalable, resilient microservices architectures with clear service boundaries and effective communication patterns.

## Service Decomposition Strategies

### Domain-Driven Design (DDD) Approach

Decompose around business capabilities and bounded contexts:

```
┌─────────────────────────────────────────────────────────────┐
│                      E-Commerce Platform                     │
├─────────────────┬─────────────────┬─────────────────────────┤
│  User Service   │  Order Service  │   Inventory Service     │
│  - Profile      │  - Cart         │   - Stock levels        │
│  - Auth         │  - Checkout     │   - Reservations        │
│  - Preferences  │  - History      │   - Suppliers           │
├─────────────────┼─────────────────┼─────────────────────────┤
│ Payment Service │ Shipping Service│ Notification Service    │
│ - Processing    │ - Labels        │ - Email                 │
│ - Refunds       │ - Tracking      │ - Push                  │
│ - Fraud check   │ - Carriers      │ - SMS                   │
└─────────────────┴─────────────────┴─────────────────────────┘
```

### Decomposition Patterns

| Pattern | When to Use | Trade-offs |
|---------|-------------|------------|
| **Decompose by Business Capability** | Clear business domains | May create too many services |
| **Decompose by Subdomain** | Complex domains (DDD) | Requires domain expertise |
| **Strangler Fig Pattern** | Migrating monoliths | Gradual migration, dual maintenance |
| **Branch by Abstraction** | Extracting specific features | Intermediate complexity layer |

### Service Size Guidelines

**Good Service Boundaries:**
- Single responsibility (one business capability)
- Independent deployability
- Owns its data (database per service)
- Team can understand in 1-2 weeks
- 2-15 person team can own 1-3 services

**Anti-Patterns:**
- Nano-services (overhead > value)
- Shared databases between services
- Circular dependencies
- Chatty services (excessive cross-service calls)

## Inter-Service Communication

### Synchronous (Request-Response)

**REST/gRPC for:**
- Real-time requirements
- Simple query operations
- Client-facing APIs

```python
# REST example with circuit breaker
import requests
from circuitbreaker import circuit

@circuit(failure_threshold=5, recovery_timeout=30)
def get_user(user_id):
    response = requests.get(f"http://user-service/users/{user_id}")
    response.raise_for_status()
    return response.json()

# gRPC example
import grpc
from user_pb2 import GetUserRequest
from user_pb2_grpc import UserServiceStub

channel = grpc.insecure_channel('user-service:50051')
stub = UserServiceStub(channel)
user = stub.GetUser(GetUserRequest(id=user_id))
```

**Trade-offs:**
- ✅ Simple to understand and debug
- ✅ Immediate consistency
- ❌ Tight coupling (temporal)
- ❌ Cascading failures possible

### Asynchronous (Message-Based)

**Message Queue for:**
- Background processing
- Event-driven updates
- High-throughput scenarios

```python
# Event publishing with RabbitMQ
import pika
import json

def publish_order_created(order):
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    
    event = {
        'type': 'order.created',
        'order_id': order.id,
        'user_id': order.user_id,
        'amount': order.total_amount,
        'timestamp': order.created_at.isoformat()
    }
    
    channel.basic_publish(
        exchange='orders',
        routing_key='order.created',
        body=json.dumps(event),
        properties=pika.BasicProperties(
            delivery_mode=2,  # Persistent
            content_type='application/json'
        )
    )
    connection.close()

# Event consumer
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'order-events',
    bootstrap_servers=['kafka:9092'],
    group_id='inventory-service',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

for message in consumer:
    event = message.value
    if event['type'] == 'order.created':
        reserve_inventory(event['order_id'], event['items'])
```

**Trade-offs:**
- ✅ Loose coupling
- ✅ Resilience (async recovery)
- ✅ Scalability
- ❌ Eventual consistency
- ❌ Complexity (debugging, ordering)

### Communication Decision Matrix

| Scenario | Pattern | Technology |
|----------|---------|------------|
| User queries profile | Sync | REST/gRPC |
| Place order | Async | Message Queue + Saga |
| Process payment | Async | Message Queue |
| Send notification | Async | Event Bus |
| Get real-time stock | Sync | gRPC |
| Update search index | Async | Event stream |

## Service Discovery

### Client-Side Discovery

Services query registry directly:

```python
# Consul client-side discovery
import consul
import requests

c = consul.Consul(host='consul-server')

# Register service
c.agent.service.register(
    name='order-service',
    service_id='order-service-1',
    address='10.0.0.5',
    port=8080,
    check=consul.Check.http('http://10.0.0.5:8080/health', interval='10s')
)

# Discover and call
index, services = c.health.service('payment-service')
healthy = [s for s in services if s['Checks'][0]['Status'] == 'passing']
target = random.choice(healthy)

response = requests.post(
    f"http://{target['Service']['Address']}:{target['Service']['Port']}/pay"
)
```

### Server-Side Discovery (Load Balancer)

```yaml
# Kubernetes Service (server-side discovery)
apiVersion: v1
kind: Service
metadata:
  name: order-service
spec:
  selector:
    app: order-service
  ports:
    - port: 80
      targetPort: 8080
  type: ClusterIP

---
# NGINX upstream with health checks
upstream order_service {
    least_conn;
    server order-1:8080 weight=5;
    server order-2:8080 weight=5;
    server order-3:8080 backup;
    
    keepalive 32;
    
    check interval=3000 rise=2 fall=3 timeout=1000;
}
```

### Service Mesh (Istio/Linkerd)

```yaml
# Istio DestinationRule for traffic management
apiVersion: networking.istio.io/v1beta1
kind: DestinationRule
metadata:
  name: order-service
spec:
  host: order-service
  trafficPolicy:
    loadBalancer:
      simple: LEAST_CONN
    connectionPool:
      tcp:
        maxConnections: 100
      http:
        http1MaxPendingRequests: 50
    outlierDetection:
      consecutiveErrors: 5
      interval: 30s
      baseEjectionTime: 30s
  subsets:
    - name: v1
      labels:
        version: v1
    - name: v2
      labels:
        version: v2
```

## API Gateway Patterns

### Gateway Responsibilities

```
┌─────────────────────────────────────────────────────────────┐
│                        API Gateway                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  Auth/JWT   │  │ Rate Limit  │  │  Request Routing    │  │
│  │  Validation │  │   (Redis)   │  │  (/users → svc)     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   SSL/TLS   │  │   Caching   │  │  Protocol Transform │  │
│  │ Termination │  │   (CDN)     │  │  (REST ↔ gRPC)      │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Kong Gateway Configuration

```yaml
# kong.yml declarative configuration
_format_version: "3.0"

services:
  - name: user-service
    url: http://user-service:8080
    routes:
      - name: user-routes
        paths:
          - /api/users
    plugins:
      - name: rate-limiting
        config:
          minute: 100
          policy: redis
          redis_host: redis
      - name: jwt
        config:
          uri_param_names: []
          cookie_names: []
          key_claim_name: iss
          secret_is_base64: false
          claims_to_verify:
            - exp
      - name: cors
        config:
          origins:
            - "https://app.example.com"
          methods:
            - GET
            - POST
            - PUT
            - DELETE
          headers:
            - Authorization
            - Content-Type
```

### Backend-for-Frontend (BFF) Pattern

```javascript
// Mobile BFF - aggregates for mobile needs
app.get('/api/mobile/dashboard', async (req, res) => {
    const [user, orders, notifications] = await Promise.all([
        userService.getUser(req.user.id),
        orderService.getRecentOrders(req.user.id, limit=5),
        notificationService.getUnread(req.user.id)
    ]);
    
    // Return optimized payload for mobile
    res.json({
        user: { name: user.name, avatar: user.avatar_url },
        order_count: orders.length,
        recent_orders: orders.map(o => ({
            id: o.id,
            status: o.status,
            total: o.total
        })),
        unread_notifications: notifications.count
    });
});

// Web BFF - different aggregation for web
app.get('/api/web/dashboard', async (req, res) => {
    // More detailed data for desktop
    const [user, orders, recommendations] = await Promise.all([
        userService.getUserWithDetails(req.user.id),
        orderService.getOrders(req.user.id, limit=20),
        recommendationService.getForUser(req.user.id)
    ]);
    
    res.json({ /* fuller response */ });
});
```

## Distributed Transactions: Saga Pattern

### Choreography-Based Saga

Services react to events, no central coordinator:

```
┌──────────────┐     order.created      ┌──────────────┐
│ Order Service│ ───────────────────────>│Payment Service│
└──────────────┘                         └──────────────┘
                                                  │
                                                  │ payment.processed
                                                  v
                                          ┌──────────────┐
                                          │Inventory Svc │
                                          └──────────────┘
                                                  │
                                                  │ inventory.reserved
                                                  v
                                          ┌──────────────┐
                                          │Shipping Svc  │
                                          └──────────────┘
```

```python
# Payment Service - Choreography participant
@event_handler('order.created')
def handle_order_created(event):
    order_id = event['order_id']
    amount = event['amount']
    
    try:
        payment = process_payment(order_id, amount)
        publish_event('payment.processed', {
            'order_id': order_id,
            'payment_id': payment.id,
            'status': 'success'
        })
    except PaymentError as e:
        publish_event('payment.failed', {
            'order_id': order_id,
            'reason': str(e)
        })

# Compensation for payment failure
@event_handler('inventory.reservation_failed')
def handle_inventory_failure(event):
    order_id = event['order_id']
    refund_payment(order_id)  # Compensation
    publish_event('payment.refunded', {'order_id': order_id})
```

### Orchestration-Based Saga

Central coordinator manages the flow:

```python
# Saga Orchestrator
class OrderSaga:
    def __init__(self, saga_id, order_data):
        self.saga_id = saga_id
        self.order_data = order_data
        self.state = 'started'
        self.compensations = []
    
    async def execute(self):
        try:
            # Step 1: Reserve Inventory
            reservation = await inventory_service.reserve(
                self.order_data['items']
            )
            self.compensations.append(
                lambda: inventory_service.release_reservation(reservation.id)
            )
            
            # Step 2: Process Payment
            payment = await payment_service.charge(
                self.order_data['user_id'],
                self.order_data['total']
            )
            self.compensations.append(
                lambda: payment_service.refund(payment.id)
            )
            
            # Step 3: Create Shipment
            shipment = await shipping_service.create_shipment(
                self.order_data['address'],
                self.order_data['items']
            )
            
            # Step 4: Confirm Order
            await order_service.confirm(self.order_data['order_id'])
            
            self.state = 'completed'
            
        except Exception as e:
            await self.compensate()
            self.state = 'compensated'
            raise SagaFailedException(e)
    
    async def compensate(self):
        # Execute compensations in reverse order
        for compensation in reversed(self.compensations):
            try:
                await compensation()
            except Exception as e:
                # Log for manual intervention
                logger.error(f"Compensation failed: {e}")
```

### Saga Decision Framework

| Factor | Choreography | Orchestration |
|--------|--------------|---------------|
| Complexity | Simple (< 5 services) | Complex workflows |
| Visibility | Distributed | Centralized (saga log) |
| Coupling | Event coupling | Service coupling to orchestrator |
| Rollback | Distributed handling | Centralized compensation |
| Team Size | Small, co-located | Large, distributed |

## Event Sourcing

Store events as source of truth, derive state:

```python
# Event definitions
@dataclass
class Event:
    event_id: str
    aggregate_id: str
    event_type: str
    timestamp: datetime
    data: dict

@dataclass
class OrderCreated(Event):
    event_type = 'order.created'
    user_id: str
    items: List[OrderItem]

@dataclass
class OrderPaymentProcessed(Event):
    event_type = 'order.payment_processed'
    payment_id: str
    amount: Decimal

@dataclass
class OrderShipped(Event):
    event_type = 'order.shipped'
    tracking_number: str
    carrier: str

# Event Store
class EventStore:
    def __init__(self, db):
        self.db = db
    
    def append(self, event: Event):
        # Optimistic concurrency control
        current_version = self.get_version(event.aggregate_id)
        
        self.db.execute("""
            INSERT INTO events (aggregate_id, event_type, data, version)
            VALUES (%s, %s, %s, %s)
        """, (event.aggregate_id, event.event_type, 
              json.dumps(event.data), current_version + 1))
    
    def get_events(self, aggregate_id: str) -> List[Event]:
        rows = self.db.execute("""
            SELECT * FROM events 
            WHERE aggregate_id = %s 
            ORDER BY version ASC
        """, (aggregate_id,))
        return [self._deserialize(row) for row in rows]

# Aggregate reconstruction
class Order:
    def __init__(self, order_id: str):
        self.order_id = order_id
        self.status = 'pending'
        self.items = []
        self.payment_id = None
        self.tracking_number = None
        self.version = 0
    
    def apply_event(self, event: Event):
        handlers = {
            'order.created': self._on_created,
            'order.payment_processed': self._on_payment,
            'order.shipped': self._on_shipped,
        }
        handler = handlers.get(event.event_type)
        if handler:
            handler(event)
        self.version += 1
    
    def _on_created(self, event):
        self.user_id = event.data['user_id']
        self.items = event.data['items']
        self.status = 'created'
    
    def _on_payment(self, event):
        self.payment_id = event.data['payment_id']
        self.status = 'paid'
    
    def _on_shipped(self, event):
        self.tracking_number = event.data['tracking_number']
        self.status = 'shipped'

# Rebuild aggregate from events
def load_order(order_id: str, event_store: EventStore) -> Order:
    order = Order(order_id)
    events = event_store.get_events(order_id)
    
    for event in events:
        order.apply_event(event)
    
    return order
```

### CQRS with Event Sourcing

```python
# Command side (write model)
class OrderCommandHandler:
    def __init__(self, event_store):
        self.event_store = event_store
    
    def create_order(self, cmd: CreateOrderCommand):
        order = Order(cmd.order_id)
        order.create(cmd.user_id, cmd.items)
        
        for event in order.pending_events:
            self.event_store.append(event)
        
        return order.order_id

# Query side (read model)
class OrderQueryHandler:
    def __init__(self, read_db):
        self.db = read_db
    
    def get_order_summary(self, order_id: str) -> OrderSummary:
        # Optimized read model
        row = self.db.execute("""
            SELECT order_id, status, total, item_count
            FROM order_summaries
            WHERE order_id = %s
        """, (order_id,)).fetchone()
        
        return OrderSummary(**row)
    
    def search_orders(self, query: OrderSearchQuery) -> List[OrderSummary]:
        # Complex query on denormalized data
        sql = """
            SELECT * FROM order_summaries
            WHERE user_id = %s
            AND created_at BETWEEN %s AND %s
            ORDER BY created_at DESC
            LIMIT %s OFFSET %s
        """
        # ...

# Event projection (updates read model)
@event_handler('order.created')
def project_order_created(event):
    db.execute("""
        INSERT INTO order_summaries (order_id, user_id, status, created_at)
        VALUES (%s, %s, %s, %s)
    """, (event['order_id'], event['user_id'], 'created', event['timestamp']))

@event_handler('order.payment_processed')
def project_payment_processed(event):
    db.execute("""
        UPDATE order_summaries
        SET status = 'paid', total = %s
        WHERE order_id = %s
    """, (event['amount'], event['order_id']))
```

## Resilience Patterns

### Circuit Breaker

```python
from circuitbreaker import circuit
import requests

@circuit(failure_threshold=5, recovery_timeout=30, expected_exception=requests.RequestException)
def call_payment_service(payload):
    return requests.post('http://payment-service/charge', json=payload)

# State transitions:
# CLOSED → (5 failures) → OPEN → (30s) → HALF_OPEN → (success) → CLOSED
#                                           ↓ (failure)
#                                         OPEN
```

### Bulkhead Pattern

```python
from concurrent.futures import ThreadPoolExecutor
import functools

# Isolate thread pools per service
executors = {
    'payment': ThreadPoolExecutor(max_workers=10, thread_name_prefix='payment'),
    'inventory': ThreadPoolExecutor(max_workers=10, thread_name_prefix='inventory'),
    'shipping': ThreadPoolExecutor(max_workers=5, thread_name_prefix='shipping'),
}

def with_bulkhead(service_name):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            executor = executors[service_name]
            future = executor.submit(func, *args, **kwargs)
            return future.result(timeout=5)  # Timeout protection
        return wrapper
    return decorator

@with_bulkhead('payment')
def process_payment(order):
    # Runs in isolated thread pool
    pass
```

### Retry with Exponential Backoff

```python
import random
import time
from functools import wraps

def retry_with_backoff(max_retries=3, base_delay=1, max_delay=60):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except TransientError as e:
                    if attempt == max_retries:
                        raise
                    
                    # Exponential backoff with jitter
                    delay = min(base_delay * (2 ** attempt), max_delay)
                    jitter = random.uniform(0, delay * 0.1)
                    time.sleep(delay + jitter)
            
            raise MaxRetriesExceeded()
        return wrapper
    return decorator

@retry_with_backoff(max_retries=3, base_delay=1)
def call_external_service():
    # May fail transiently
    pass
```

## Monitoring & Observability

### Distributed Tracing

```python
from opentelemetry import trace
from opentelemetry.propagate import extract, inject

tracer = trace.get_tracer(__name__)

# Automatic context propagation
def handle_order_request(request):
    # Extract trace context from incoming request
    context = extract(request.headers)
    
    with tracer.start_as_current_span('process_order', context=context):
        # This span is child of the incoming trace
        with tracer.start_as_current_span('validate_order'):
            validate_order(request.order)
        
        with tracer.start_as_current_span('charge_payment'):
            # Propagate context to downstream service
            headers = {}
            inject(headers)
            payment_service.charge(headers=headers)
```

### Health Checks

```python
from flask import Flask, jsonify
import psutil

app = Flask(__name__)

@app.route('/health/live')
def liveness():
    """Kubernetes liveness probe - is the process running?"""
    return jsonify({'status': 'alive'}), 200

@app.route('/health/ready')
def readiness():
    """Kubernetes readiness probe - can it serve traffic?"""
    checks = {
        'database': check_database(),
        'cache': check_cache(),
        'message_queue': check_queue(),
    }
    
    if all(checks.values()):
        return jsonify({'status': 'ready', 'checks': checks}), 200
    else
        return jsonify({'status': 'not_ready', 'checks': checks}), 503

@app.route('/health/startup')
def startup():
    """Kubernetes startup probe - has it started successfully?"""
    # Check if initial setup completed
    if app.config.get('initialized'):
        return jsonify({'status': 'started'}), 200
    return jsonify({'status': 'starting'}), 503
```

## Deployment Patterns

### Blue-Green Deployment

```yaml
# Kubernetes blue-green
apiVersion: apps/v1
kind: Deployment
metadata:
  name: order-service-blue
spec:
  replicas: 3
  selector:
    matchLabels:
      app: order-service
      version: blue
  template:
    metadata:
      labels:
        app: order-service
        version: blue
    spec:
      containers:
        - name: order-service
          image: order-service:v1.0.0

---
apiVersion: v1
kind: Service
metadata:
  name: order-service
spec:
  selector:
    app: order-service
    version: blue  # Switch to 'green' for cutover
  ports:
    - port: 80
      targetPort: 8080
```

### Canary Deployment

```yaml
# Istio canary
apiVersion: networking.istio.io/v1beta1
kind: VirtualService
metadata:
  name: order-service
spec:
  hosts:
    - order-service
  http:
    - match:
        - headers:
            canary:
              exact: "true"
      route:
        - destination:
            host: order-service
            subset: v2
          weight: 100
    - route:
        - destination:
            host: order-service
            subset: v1
          weight: 95
        - destination:
            host: order-service
            subset: v2
          weight: 5
```

---

*Last updated: 2026-04-09*
