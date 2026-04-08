---
name: system-design
description: |
  Design scalable distributed systems and prepare for system design interviews.
  Covers CAP theorem trade-offs, horizontal/vertical scaling strategies, load balancing algorithms, database sharding approaches, rate limiting strategies, circuit breaker patterns, and caching at scale.
  Use when architecting high-scale systems, designing for reliability, preparing for system design interviews, implementing sharding, or configuring rate limiting.
---


# System Design

Comprehensive guide for designing scalable, reliable distributed systems.

## CAP Theorem

**Pick two: Consistency, Availability, Partition Tolerance**

```
         ┌─────────────┐
         │ Partition   │
         │ Tolerance   │
         └──────┬──────┘
                │
       ┌────────┴────────┐
       │                 │
  ┌────┴────┐       ┌────┴────┐
  │   CP    │       │   AP    │
  │Consistent│       │Available│
  │(MongoDB, │       │(Cassandra│
  │  Redis)  │       │  DynamoDB)│
  └─────────┘       └─────────┘
```

### System Types

| Type | Characteristics | Examples |
|------|-----------------|----------|
| **CP** | Strong consistency, sacrifice availability during partitions | Bank transactions, inventory |
| **AP** | Always available, eventual consistency | Social media feeds, analytics |
| **CA** | Consistency + Availability (no partition tolerance) | Single-node databases |

### PACELC Extension

**If Partitioned, choose Availability or Consistency; Else, choose Latency or Consistency:**

```
PACELC: If P then A or C, Else L or C

Systems:
- DynamoDB: PA/EL (Available, Low latency)
- MongoDB: CP/EC (Consistent, Else consistent)
- Cassandra: PA/EL (Tunable consistency)
```

## Scaling Strategies

### Horizontal Scaling (Scale Out)

Add more machines:

```
Before:              After:
┌─────────┐         ┌─────────┐ ┌─────────┐ ┌─────────┐
│ Server  │   →     │ Server 1│ │ Server 2│ │ Server 3│
│ 1000 req│         │ 333 req │ │ 333 req │ │ 334 req │
└─────────┘         └─────────┘ └─────────┘ └─────────┘
```

**Characteristics:**
- ✅ Unlimited scaling (add nodes)
- ✅ Fault tolerance (node failure)
- ✅ Cost-effective (commodity hardware)
- ❌ Complexity (distributed state)
- ❌ Network overhead

### Vertical Scaling (Scale Up)

Bigger machine:

```
Before:              After:
┌─────────┐         ┌─────────┐
│ 4 cores │   →     │ 32 cores│
│ 16 GB   │         │ 256 GB  │
│ 1 TB    │         │ 10 TB   │
└─────────┘         └─────────┘
```

**Characteristics:**
- ✅ Simple (no code changes)
- ✅ Low latency (no network)
- ❌ Hardware limits
- ❌ Single point of failure
- ❌ Expensive (high-end hardware)

### Scaling Decision Matrix

| Factor | Horizontal | Vertical |
|--------|------------|----------|
| Initial complexity | Higher | Lower |
| Max scale | Virtually unlimited | Hardware limited |
| Cost at scale | Lower | Higher |
| Fault tolerance | Built-in | Requires HA setup |
| State management | Distributed | Single node |
| Best for | Web services, stateless | Databases, stateful |

## Load Balancing

### Algorithms

```python
# Round Robin
servers = ['A', 'B', 'C']
current = 0

def round_robin():
    global current
    server = servers[current % len(servers)]
    current += 1
    return server

# Least Connections
server_connections = {'A': 5, 'B': 2, 'C': 8}

def least_connections():
    return min(server_connections, key=server_connections.get)

# Weighted Round Robin
server_weights = {'A': 5, 'B': 3, 'C': 2}
# Sequence: A,A,A,A,A,B,B,B,C,C

# IP Hash (session stickiness)
import hashlib

def ip_hash(client_ip):
    hash_val = int(hashlib.md5(client_ip.encode()).hexdigest(), 16)
    return servers[hash_val % len(servers)]
```

### Layer 4 vs Layer 7

| | Layer 4 (Transport) | Layer 7 (Application) |
|--|---------------------|------------------------|
| **Works on** | IP + Port | HTTP headers, content |
| **Speed** | Faster | Slower (inspects packets) |
| **Routing** | Simple | Content-based |
| **SSL** | Pass-through | Termination |
| **Use case** | TCP traffic, databases | Web apps, API gateways |

### NGINX Load Balancer Configuration

```nginx
upstream backend {
    least_conn;  # or ip_hash, round_robin (default)
    
    server backend1.example.com weight=5;
    server backend2.example.com weight=5;
    server backend3.example.com backup;  # Only if others fail
    
    keepalive 32;
    
    # Health checks
    server backend1.example.com max_fails=3 fail_timeout=30s;
}

server {
    listen 80;
    
    location / {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        
        # Timeouts
        proxy_connect_timeout 5s;
        proxy_send_timeout 10s;
        proxy_read_timeout 10s;
    }
    
    # Health check endpoint
    location /health {
        access_log off;
        return 200 "healthy\n";
        add_header Content-Type text/plain;
    }
}
```

### Global Server Load Balancing (GSLB)

```
User in India ──┐
                ├──► DNS ──► Nearest healthy datacenter
User in US ─────┘           (Latency-based routing)
```

```yaml
# AWS Route53 latency-based routing
Resources:
  LatencyRecordUS:
    Type: AWS::Route53::RecordSet
    Properties:
      HostedZoneId: !Ref HostedZone
      Name: api.example.com
      Type: A
      SetIdentifier: us-east
      Region: us-east-1
      HealthCheckId: !Ref USEastHealthCheck
      AliasTarget:
        DNSName: !GetAtt USEastLB.DNSName
        HostedZoneId: !GetAtt USEastLB.CanonicalHostedZoneNameID
```

## Database Sharding

### Sharding Strategies

```
┌─────────────────────────────────────────────────────────────┐
│                     Before Sharding                          │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Single Database (10TB)                  │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                     After Sharding                           │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │  Shard A    │ │  Shard B    │ │  Shard C    │           │
│  │  Users 1-1M │ │  Users 1M-2M│ │  Users 2M-3M│           │
│  │   (3TB)     │ │   (3TB)     │ │   (4TB)     │           │
│  └─────────────┘ └─────────────┘ └─────────────┘           │
└─────────────────────────────────────────────────────────────┘
```

### Sharding Approaches

**Range-Based Sharding:**

```python
# User IDs 1-1000000 → Shard 1, 1000001-2000000 → Shard 2, etc.

def get_shard(user_id):
    shard_size = 1000000
    shard_num = (user_id - 1) // shard_size
    return f"shard_{shard_num + 1}"

# Pros: Easy range queries
# Cons: Hot shards (new users all go to latest shard)
```

**Hash-Based Sharding:**

```python
import hashlib

def get_shard(user_id, num_shards=16):
    hash_val = int(hashlib.md5(str(user_id).encode()).hexdigest(), 16)
    return f"shard_{(hash_val % num_shards) + 1}"

# Pros: Even distribution
# Cons: Range queries require scanning all shards
```

**Consistent Hashing:**

```python
# Minimize reorganization when adding/removing shards
import hashlib
import bisect

class ConsistentHashRing:
    def __init__(self, replicas=150):
        self.replicas = replicas
        self.ring = {}
        self.sorted_keys = []
    
    def add_node(self, node):
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            self.ring[key] = node
            bisect.insort(self.sorted_keys, key)
    
    def remove_node(self, node):
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            del self.ring[key]
            self.sorted_keys.remove(key)
    
    def get_node(self, key):
        if not self.ring:
            return None
        hash_val = self._hash(key)
        idx = bisect.bisect_right(self.sorted_keys, hash_val)
        if idx == len(self.sorted_keys):
            idx = 0
        return self.ring[self.sorted_keys[idx]]
    
    def _hash(self, key):
        return int(hashlib.md5(key.encode()).hexdigest(), 16)
```

### Sharding with Proxy (Vitess Example)

```yaml
# Vitess keyspace configuration
keyspaces:
  - name: user_keyspace
    sharded: true
    vindexes:
      - name: hash
        type: hash
    tables:
      - name: users
        column_vindexes:
          - column: user_id
            name: hash
      - name: user_orders
        column_vindexes:
          - column: user_id
            name: hash
```

## Rate Limiting

### Algorithms

**Token Bucket:**

```python
import time
from threading import Lock

class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity  # Max tokens
        self.tokens = capacity    # Current tokens
        self.refill_rate = refill_rate  # Tokens per second
        self.last_refill = time.time()
        self.lock = Lock()
    
    def allow_request(self, tokens=1):
        with self.lock:
            self._refill()
            
            if self.tokens >= tokens:
                self.tokens -= tokens
                return True
            return False
    
    def _refill(self):
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(
            self.capacity,
            self.tokens + elapsed * self.refill_rate
        )
        self.last_refill = now

# Usage: 100 requests per minute with burst of 10
bucket = TokenBucket(capacity=10, refill_rate=100/60)
```

**Sliding Window Log:**

```python
import time
from collections import deque

class SlidingWindowLog:
    def __init__(self, window_size, max_requests):
        self.window_size = window_size  # seconds
        self.max_requests = max_requests
        self.requests = deque()
        self.lock = Lock()
    
    def allow_request(self):
        with self.lock:
            now = time.time()
            
            # Remove old requests
            while self.requests and self.requests[0] <= now - self.window_size:
                self.requests.popleft()
            
            if len(self.requests) < self.max_requests:
                self.requests.append(now)
                return True
            return False

# Usage: 100 requests per minute
limiter = SlidingWindowLog(window_size=60, max_requests=100)
```

**Sliding Window Counter (Redis):**

```python
import redis
import math

class SlidingWindowCounter:
    def __init__(self, redis_client, window_size, max_requests):
        self.r = redis_client
        self.window_size = window_size
        self.max_requests = max_requests
    
    def allow_request(self, key):
        pipeline = self.r.pipeline()
        now = time.time()
        window_start = now - self.window_size
        
        # Remove old entries
        pipeline.zremrangebyscore(key, 0, window_start)
        
        # Count current window
        pipeline.zcard(key)
        
        # Add current request
        pipeline.zadd(key, {str(now): now})
        
        # Set expiry
        pipeline.expire(key, self.window_size)
        
        results = pipeline.execute()
        current_count = results[1]
        
        return current_count < self.max_requests
```

### Distributed Rate Limiting

```python
# Rate limiter using Redis Lua script for atomicity
RATE_LIMIT_SCRIPT = """
local key = KEYS[1]
local window = tonumber(ARGV[1])
local limit = tonumber(ARGV[2])
local now = tonumber(ARGV[3])

-- Remove old entries
redis.call('ZREMRANGEBYSCORE', key, 0, now - window)

-- Count current
local current = redis.call('ZCARD', key)

if current < limit then
    redis.call('ZADD', key, now, now)
    redis.call('EXPIRE', key, window)
    return {1, limit - current - 1}
else
    local oldest = redis.call('ZRANGE', key, 0, 0, 'WITHSCORES')
    local retry_after = math.ceil(oldest[2] + window - now)
    return {0, retry_after}
end
"""

class DistributedRateLimiter:
    def __init__(self, redis_client):
        self.r = redis_client
        self.script = self.r.register_script(RATE_LIMIT_SCRIPT)
    
    def is_allowed(self, key, limit, window):
        now = time.time()
        result = self.script(
            keys=[key],
            args=[window, limit, now]
        )
        allowed = result[0] == 1
        remaining = result[1]
        
        return {
            'allowed': allowed,
            'remaining': remaining if allowed else 0,
            'retry_after': result[1] if not allowed else None
        }
```

### Rate Limit Headers

```python
from flask import Flask, jsonify, make_response

app = Flask(__name__)

@app.route('/api/data')
def get_data():
    key = f"rate_limit:{request.remote_addr}"
    result = rate_limiter.is_allowed(key, limit=100, window=60)
    
    response = make_response(jsonify(data=get_data()))
    
    # Standard rate limit headers
    response.headers['X-RateLimit-Limit'] = '100'
    response.headers['X-RateLimit-Remaining'] = str(result['remaining'])
    response.headers['X-RateLimit-Reset'] = str(int(time.time()) + 60)
    
    if not result['allowed']:
        response.status_code = 429
        response.headers['Retry-After'] = str(result['retry_after'])
        return response
    
    return response
```

## Circuit Breakers

### Circuit Breaker States

```
┌─────────────┐
│   CLOSED    │  ← Normal operation, requests pass through
│  (Healthy)  │
└──────┬──────┘
       │ Failure threshold reached
       v
┌─────────────┐
│    OPEN     │  ← Blocking requests, returning error fast
│  (Failing)  │
└──────┬──────┘
       │ Timeout elapsed
       v
┌─────────────┐
│ HALF_OPEN   │  ← Testing if service recovered
│  (Testing)  │
└─────────────┘
       │ Success → CLOSED
       │ Failure → OPEN
```

### Circuit Breaker Implementation

```python
from enum import Enum
import time
import threading

class State(Enum):
    CLOSED = 'closed'
    OPEN = 'open'
    HALF_OPEN = 'half_open'

class CircuitBreaker:
    def __init__(self, 
                 failure_threshold=5,
                 recovery_timeout=30,
                 half_open_max_calls=3):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.half_open_max_calls = half_open_max_calls
        
        self.state = State.CLOSED
        self.failure_count = 0
        self.success_count = 0
        self.last_failure_time = None
        self.half_open_calls = 0
        self.lock = threading.Lock()
    
    def call(self, func, *args, **kwargs):
        with self.lock:
            if self.state == State.OPEN:
                if self._should_attempt_reset():
                    self.state = State.HALF_OPEN
                    self.half_open_calls = 0
                    self.success_count = 0
                else:
                    raise CircuitBreakerOpen("Service temporarily unavailable")
            
            if self.state == State.HALF_OPEN:
                if self.half_open_calls >= self.half_open_max_calls:
                    raise CircuitBreakerOpen("Half-open limit reached")
                self.half_open_calls += 1
        
        # Execute outside lock
        try:
            result = func(*args, **kwargs)
            self._on_success()
            return result
        except Exception as e:
            self._on_failure()
            raise
    
    def _on_success(self):
        with self.lock:
            if self.state == State.HALF_OPEN:
                self.success_count += 1
                if self.success_count >= self.half_open_max_calls:
                    self._reset()
            else:
                self.failure_count = 0
    
    def _on_failure(self):
        with self.lock:
            self.failure_count += 1
            self.last_failure_time = time.time()
            
            if self.state == State.HALF_OPEN:
                self.state = State.OPEN
            elif self.failure_count >= self.failure_threshold:
                self.state = State.OPEN
    
    def _should_attempt_reset(self):
        return (time.time() - self.last_failure_time) >= self.recovery_timeout
    
    def _reset(self):
        self.state = State.CLOSED
        self.failure_count = 0
        self.success_count = 0
        self.half_open_calls = 0

# Decorator usage
circuit = CircuitBreaker(failure_threshold=5, recovery_timeout=30)

@circuit
def call_payment_service(order_id):
    return requests.post(f"http://payment-service/charge/{order_id}")
```

### Bulkhead Pattern

```python
from concurrent.futures import ThreadPoolExecutor, TimeoutError
import functools

class Bulkhead:
    def __init__(self, name, max_concurrent, max_queue=100):
        self.name = name
        self.executor = ThreadPoolExecutor(
            max_workers=max_concurrent,
            thread_name_prefix=name
        )
        self.max_queue = max_queue
        self.semaphore = threading.Semaphore(max_queue)
    
    def execute(self, func, timeout=5, *args, **kwargs):
        if not self.semaphore.acquire(timeout=0):
            raise BulkheadFull(f"Bulkhead '{self.name}' is full")
        
        try:
            future = self.executor.submit(func, *args, **kwargs)
            return future.result(timeout=timeout)
        finally:
            self.semaphore.release()

# Configure bulkheads per dependency
bulkheads = {
    'payment': Bulkhead('payment', max_concurrent=10),
    'inventory': Bulkhead('inventory', max_concurrent=20),
    'shipping': Bulkhead('shipping', max_concurrent=5),
}

def with_bulkhead(service_name):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return bulkheads[service_name].execute(func, *args, **kwargs)
        return wrapper
    return decorator
```

## Design Interview Prep

### System Design Framework (4S)

```
1. SCOPE (5 min)
   - Functional requirements
   - Non-functional requirements
   - Scale (users, QPS, data size)

2. SKETCH (15 min)
   - High-level design
   - API design
   - Data model

3. SCALE (15 min)
   - Bottlenecks
   - Trade-offs
   - Deep dive (sharding, caching, etc.)

4. SOLIDIFY (5 min)
   - Failure scenarios
   - Monitoring
   - Future evolution
```

### Common System Design Problems

| System | Key Considerations | Technologies |
|--------|-------------------|--------------|
| **URL Shortener** | Hash generation, collision handling, analytics | Base62, Redis, SQL |
| **Twitter Feed** | Fan-out (push vs pull), timeline generation | Redis, Kafka, Cassandra |
| **Rate Limiter** | Algorithm, distributed sync, precision | Redis, Lua, Token bucket |
| **Key-Value Store** | Consistency, partitioning, replication | Gossip, Vector clocks |
| **Chat System** | Real-time delivery, presence, history | WebSocket, MQTT, Redis |
| **Search Engine** | Indexing, ranking, query parsing | Elasticsearch, TF-IDF |
| **Video Streaming** | CDN, adaptive bitrate, encoding | HLS, DASH, CloudFront |

### URL Shortener Example

```
Requirements:
- Shorten: POST /shorten {url} → {short_url}
- Redirect: GET /:short_code → 302 to original
- Analytics: GET /:short_code/stats

Scale:
- 100M new URLs/day = 1000 writes/sec
- 10B reads/day = 100K reads/sec
- 10:1 read:write ratio

Design:
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Client    │────>│  Load Bal.  │────>│  API Servers│
└─────────────┘     └─────────────┘     └──────┬──────┘
                                               │
                    ┌──────────────────────────┼──────────┐
                    │                          │          │
                    v                          v          v
            ┌─────────────┐            ┌─────────────┐  ┌─────────────┐
            │    Cache    │            │    SQL DB   │  │   Analytics │
            │   (Redis)   │            │(URL mappings│  │   (Kafka)   │
            └─────────────┘            └─────────────┘  └─────────────┘

Short Code Generation:
- Option 1: Hash (MD5) → collision risk
- Option 2: Base62 encoding of auto-increment ID
- Option 3: Pre-generated keys in Redis set

URL Mapping Table:
┌─────────────┬─────────────┬─────────────┬─────────────┐
│  short_code │    url      │  created_at │  user_id    │
│  VARCHAR(7) │  TEXT       │  TIMESTAMP  │  VARCHAR    │
│  PK         │  NOT NULL   │             │  INDEX      │
└─────────────┴─────────────┴─────────────┴─────────────┘

Cache Strategy:
- Read-through cache for hot URLs
- TTL: 24 hours for active, 1 hour for others
- Pre-warm cache for popular URLs
```

### Twitter Feed Example

```
Approaches:

1. PULL (Fan-out on read)
   - Read: Get following list → Fetch tweets → Merge & sort
   - Pros: Low write cost
   - Cons: High read latency for popular users

2. PUSH (Fan-out on write)
   - Write: Post tweet → Push to all followers' timelines
   - Read: Simple timeline fetch
   - Pros: Fast reads
   - Cons: High write cost for celebrities

3. HYBRID
   - Normal users: PUSH to all followers
   - Celebrities (>1M followers): PULL on read

Timeline Service:
┌─────────────┐     ┌─────────────────────────────────────┐
│   User      │────>│          Timeline Service            │
│  Request    │     │  ┌─────────┐  ┌─────────┐           │
└─────────────┘     │  │  Cache  │  │   DB    │           │
                    │  │ (Redis) │  │(Cassand)│           │
                    │  └────┬────┘  └────┬────┘           │
                    │       └────────────┘                │
                    └─────────────────────────────────────┘

Data Model:
- User table: user_id, username, followers_count
- Tweet table: tweet_id, user_id, content, timestamp
- Timeline (Redis): user_id → sorted set of (timestamp, tweet_id)

Fan-out Service (Async):
- Post tweet → Kafka topic
- Consumer: For each follower, add to their timeline cache
- Batch writes for efficiency
```

## Key Metrics

### Latency Numbers (2024)

| Operation | Typical Latency |
|-----------|-----------------|
| L1 cache reference | 0.5 ns |
| L2 cache reference | 7 ns |
| Main memory reference | 100 ns |
| SSD read | 50 μs |
| HDD read | 10 ms |
| Same datacenter RTT | 0.5 ms |
| Cross-country RTT | 75 ms |
| Transatlantic RTT | 150 ms |

### Throughput Estimates

| Resource | Typical Throughput |
|----------|-------------------|
| Memory read | 10 GB/s |
| SSD read | 500 MB/s |
| HDD read | 100 MB/s |
| 1 Gbps network | 125 MB/s |
| 10 Gbps network | 1.25 GB/s |

### Availability Tiers

| Tier | Availability | Downtime/Year |
|------|--------------|---------------|
| 1 | 99% (two nines) | 3.65 days |
| 2 | 99.9% (three nines) | 8.76 hours |
| 3 | 99.99% (four nines) | 52.6 minutes |
| 4 | 99.999% (five nines) | 5.26 minutes |
| 5 | 99.9999% (six nines) | 31.5 seconds |

---

*Last updated: 2026-04-09*
