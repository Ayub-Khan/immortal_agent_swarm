---
name: query-optimization
description: |
  SQL query optimization and indexing strategies.
  Covers EXPLAIN ANALYZE interpretation, index strategies (B-tree, GIN, partial),
  N+1 problem solutions, and query rewriting techniques for PostgreSQL and MySQL.
  
  Use when: Slow query detected, Query performance analysis needed, Index optimization required, N+1 query problem, Query plan analysis.
---


# Query Optimization Skill

## Table of Contents

1. [EXPLAIN ANALYZE Interpretation](#explain-analyze-interpretation)
2. [Index Strategies](#index-strategies)
3. [N+1 Problem Solutions](#n1-problem-solutions)
4. [Query Rewriting Techniques](#query-rewriting-techniques)
5. [Security Checklists](#security-checklists)

---

## EXPLAIN ANALYZE Interpretation

### Basic EXPLAIN ANALYZE

```sql
-- PostgreSQL
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT u.*, COUNT(o.id) as order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
WHERE u.created_at > '2024-01-01'
GROUP BY u.id;

-- MySQL
EXPLAIN ANALYZE
SELECT u.*, COUNT(o.id) as order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
WHERE u.created_at > '2024-01-01'
GROUP BY u.id;
```

### Understanding Query Plans

```sql
-- Example output analysis
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM users WHERE email = 'test@example.com';

-- Output:
-- Seq Scan on users  (cost=0.00..35.50 rows=1 width=244) (actual time=0.023..0.045 rows=1 loops=1)
--   Filter: (email = 'test@example.com'::text)
--   Rows Removed by Filter: 999
--   Buffers: shared read=15
-- Planning Time: 0.125 ms
-- Execution Time: 0.067 ms
```

**Key Metrics:**

| Metric | Meaning | Target |
|--------|---------|--------|
| `cost=0.00..35.50` | Estimated cost (startup..total) | Lower is better |
| `actual time=0.023..0.045` | Actual time in ms | Lower is better |
| `rows=1` | Estimated rows returned | Should match actual |
| `loops=1` | Number of iterations | Watch for nested loops |
| `Buffers: shared read=15` | Disk pages read | Lower is better |
| `Planning Time` | Query planning duration | < 10ms typically |
| `Execution Time` | Query execution duration | Context dependent |

### Common Plan Types

```sql
-- Sequential Scan (usually bad for large tables)
Seq Scan on users
  Filter: (age > 25)
  Rows Removed by Filter: 80000
-- Solution: Add index on age

-- Index Scan (good)
Index Scan using idx_users_email on users
  Index Cond: (email = 'test@example.com'::text)
-- Good: Using index to find specific row

-- Bitmap Index Scan (good for multiple rows)
Bitmap Heap Scan on orders
  Recheck Cond: (status = 'pending'::text)
  -> Bitmap Index Scan on idx_orders_status
-- Good: Efficient for returning many rows

-- Nested Loop (check if appropriate)
Nested Loop
  -> Seq Scan on users
  -> Index Scan using idx_orders_user_id on orders
-- Warning: Can be slow if outer table is large

-- Hash Join (usually good)
Hash Join
  Hash Cond: (orders.user_id = users.id)
  -> Seq Scan on orders
  -> Hash
     -> Seq Scan on users
-- Good for joining large tables

-- Merge Join (good for sorted data)
Merge Join
  Merge Cond: (users.id = orders.user_id)
  -> Index Scan using users_pkey on users
  -> Index Scan using idx_orders_user_id on orders
-- Good when both inputs are sorted
```

### Step-by-Step Analysis Procedure

```python
def analyze_query_plan(query, plan):
    """Analyze query execution plan for issues."""
    issues = []
    
    # 1. Check for sequential scans on large tables
    if 'Seq Scan' in plan and 'rows=' in plan:
        import re
        rows = int(re.search(r'rows=(\d+)', plan).group(1))
        if rows > 10000:
            issues.append({
                "type": "seq_scan_large_table",
                "severity": "high",
                "suggestion": "Add index to avoid sequential scan"
            })
    
    # 2. Check for high buffer reads
    buffers_match = re.search(r'shared read=(\d+)', plan)
    if buffers_match:
        buffers = int(buffers_match.group(1))
        if buffers > 1000:
            issues.append({
                "type": "high_buffer_reads",
                "severity": "medium",
                "suggestion": f"High buffer reads: {buffers}. Consider caching or index optimization."
            })
    
    # 3. Check execution time
    time_match = re.search(r'Execution Time: ([\d.]+) ms', plan)
    if time_match:
        exec_time = float(time_match.group(1))
        if exec_time > 100:
            issues.append({
                "type": "slow_execution",
                "severity": "high",
                "suggestion": f"Query is slow ({exec_time}ms). Consider optimization."
            })
    
    # 4. Check for nested loops with high loops count
    if 'Nested Loop' in plan:
        loops_match = re.search(r'loops=(\d+)', plan)
        if loops_match and int(loops_match.group(1)) > 1000:
            issues.append({
                "type": "nested_loop_heavy",
                "severity": "medium",
                "suggestion": "High nested loop count. Consider hash or merge join."
            })
    
    return issues
```

---

## Index Strategies

### B-Tree Index (Default)

```sql
-- Standard equality and range queries
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_orders_created_at ON orders(created_at);

-- Composite index (column order matters!)
CREATE INDEX idx_orders_user_status ON orders(user_id, status);
-- Good for: WHERE user_id = X AND status = Y
-- Good for: WHERE user_id = X (uses partial index)
-- Bad for: WHERE status = Y alone (cannot use leading column)

-- Covering index (index-only scan)
CREATE INDEX idx_users_email_covering ON users(email) INCLUDE (name, created_at);
-- Query can be satisfied entirely from index
```

### GIN Index (PostgreSQL)

```sql
-- Full-text search
CREATE INDEX idx_posts_content_search ON posts USING GIN (to_tsvector('english', content));

-- Array operations
CREATE INDEX idx_users_tags ON users USING GIN (tags);
-- Supports: WHERE tags @> ARRAY['premium']

-- JSONB operations
CREATE INDEX idx_users_metadata ON users USING GIN (metadata);
-- Supports: WHERE metadata @> '{"plan": "premium"}'

-- GIN with specific operators
CREATE INDEX idx_products_attributes ON products USING GIN (attributes jsonb_path_ops);
```

### Partial Index

```sql
-- Index only active users (smaller, faster index)
CREATE INDEX idx_users_active_email ON users(email) WHERE is_active = true;

-- Index only recent orders
CREATE INDEX idx_orders_recent ON orders(created_at) WHERE created_at > '2024-01-01';

-- Index only pending status
CREATE INDEX idx_orders_pending ON orders(user_id) WHERE status = 'pending';

-- Exclude null values
CREATE INDEX idx_users_phone ON users(phone) WHERE phone IS NOT NULL;
```

### Expression Index

```sql
-- Case-insensitive email lookup
CREATE INDEX idx_users_email_lower ON users(LOWER(email));
-- Query: WHERE LOWER(email) = LOWER('User@Example.com')

-- Date truncation
CREATE INDEX idx_orders_month ON orders(DATE_TRUNC('month', created_at));
-- Query: WHERE DATE_TRUNC('month', created_at) = '2024-01-01'

-- JSONB extraction
CREATE INDEX idx_users_plan ON users((metadata->>'plan'));
-- Query: WHERE metadata->>'plan' = 'premium'

-- Computed column
CREATE INDEX idx_users_full_name ON users((first_name || ' ' || last_name));
```

### Index Selection Guide

```python
def recommend_index(query_pattern, table_stats):
    """Recommend index type based on query pattern."""
    
    recommendations = []
    
    # Equality on single column
    if query_pattern['type'] == 'equality' and len(query_pattern['columns']) == 1:
        col = query_pattern['columns'][0]
        recommendations.append({
            "type": "btree",
            "sql": f"CREATE INDEX idx_{table_stats['name']}_{col} ON {table_stats['name']}({col});",
            "reason": "B-tree is optimal for equality lookups"
        })
    
    # Range queries
    elif query_pattern['type'] == 'range':
        col = query_pattern['columns'][0]
        recommendations.append({
            "type": "btree",
            "sql": f"CREATE INDEX idx_{table_stats['name']}_{col} ON {table_stats['name']}({col});",
            "reason": "B-tree efficiently handles range scans"
        })
    
    # Multi-column equality
    elif query_pattern['type'] == 'equality' and len(query_pattern['columns']) > 1:
        cols = ', '.join(query_pattern['columns'])
        recommendations.append({
            "type": "btree_composite",
            "sql": f"CREATE INDEX idx_{table_stats['name']}_composite ON {table_stats['name']}({cols});",
            "reason": "Composite index for multi-column filtering",
            "note": "Order columns by selectivity (most selective first)"
        })
    
    # Full-text search
    elif query_pattern['type'] == 'fulltext':
        col = query_pattern['columns'][0]
        recommendations.append({
            "type": "gin",
            "sql": f"CREATE INDEX idx_{table_stats['name']}_{col}_search ON {table_stats['name']} USING GIN (to_tsvector('english', {col}));",
            "reason": "GIN index optimized for full-text search"
        })
    
    # JSONB operations
    elif query_pattern['type'] == 'jsonb':
        recommendations.append({
            "type": "gin",
            "sql": f"CREATE INDEX idx_{table_stats['name']}_jsonb ON {table_stats['name']} USING GIN (jsonb_column);",
            "reason": "GIN index supports JSONB containment operators"
        })
    
    # Common subset with filter
    elif query_pattern.get('filter_column'):
        main_col = query_pattern['columns'][0]
        filter_col = query_pattern['filter_column']
        recommendations.append({
            "type": "partial",
            "sql": f"CREATE INDEX idx_{table_stats['name']}_{main_col}_filtered ON {table_stats['name']}({main_col}) WHERE {filter_col} = true;",
            "reason": "Partial index is smaller and faster for filtered queries"
        })
    
    return recommendations
```

### Index Maintenance

```sql
-- PostgreSQL: Analyze table after creating index
ANALYZE users;

-- Check index usage
SELECT 
    schemaname,
    tablename,
    indexname,
    idx_scan,
    idx_tup_read,
    idx_tup_fetch
FROM pg_stat_user_indexes
WHERE schemaname = 'public'
ORDER BY idx_scan DESC;

-- Find unused indexes (candidates for removal)
SELECT 
    schemaname,
    tablename,
    indexname,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size,
    idx_scan
FROM pg_stat_user_indexes
WHERE idx_scan = 0
AND indexname NOT LIKE 'pg_toast%'
ORDER BY pg_relation_size(indexrelid) DESC;

-- Check index bloat
SELECT 
    schemaname,
    tablename,
    indexname,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size,
    idx_scan
FROM pg_stat_user_indexes
WHERE schemaname = 'public'
ORDER BY pg_relation_size(indexrelid) DESC;

-- Reindex (PostgreSQL 12+)
REINDEX INDEX CONCURRENTLY idx_users_email;
```

---

## N+1 Problem Solutions

### The Problem

```python
# N+1 Problem Example (BAD)
users = User.objects.all()  # 1 query
for user in users:
    print(user.orders.count())  # N queries (one per user)
# Total: N+1 queries
```

### Solution 1: Select Related (Single Join)

```python
# Django: Use select_related for foreign keys
users = User.objects.select_related('profile').all()
for user in users:
    print(user.profile.bio)  # No additional query

# Generated SQL:
-- SELECT ... FROM users INNER JOIN profiles ON users.profile_id = profiles.id
```

### Solution 2: Prefetch Related (Separate Query)

```python
# Django: Use prefetch_related for many-to-many and reverse FK
users = User.objects.prefetch_related('orders', 'groups').all()
for user in users:
    for order in user.orders.all():  # Already loaded
        print(order.total)

# Generated SQL:
-- SELECT ... FROM users
-- SELECT ... FROM orders WHERE orders.user_id IN (1, 2, 3, ...)
-- SELECT ... FROM groups INNER JOIN user_groups ON ...
```

### Solution 3: Prefetch with Custom QuerySet

```python
# Django: Optimize prefetched query
from django.db.models import Prefetch

users = User.objects.prefetch_related(
    Prefetch(
        'orders',
        queryset=Order.objects.filter(status='completed').select_related('product'),
        to_attr='completed_orders'
    )
).all()

for user in users:
    for order in user.completed_orders:  # Only completed orders, product preloaded
        print(order.product.name)
```

### Solution 4: Annotate (Aggregation in Database)

```python
# Django: Use annotate for counts and aggregations
from django.db.models import Count, Sum, Avg

users = User.objects.annotate(
    order_count=Count('orders'),
    total_spent=Sum('orders__total'),
    avg_order_value=Avg('orders__total')
)

for user in users:
    print(f"{user.name}: {user.order_count} orders, ${user.total_spent}")

# Generated SQL:
-- SELECT users.*, 
--        COUNT(orders.id) as order_count,
--        SUM(orders.total) as total_spent,
--        AVG(orders.total) as avg_order_value
-- FROM users 
-- LEFT JOIN orders ON users.id = orders.user_id
-- GROUP BY users.id
```

### Solution 5: Raw SQL with JOIN

```sql
-- Single query solution
SELECT 
    u.id,
    u.name,
    u.email,
    COALESCE(o.order_count, 0) as order_count,
    COALESCE(o.total_spent, 0) as total_spent
FROM users u
LEFT JOIN (
    SELECT 
        user_id,
        COUNT(*) as order_count,
        SUM(total) as total_spent
    FROM orders
    GROUP BY user_id
) o ON u.id = o.user_id;
```

### Solution 6: DataLoader Pattern (GraphQL/API)

```python
# DataLoader implementation for batch loading
from promise import Promise
from promise.dataloader import DataLoader

class OrderLoader(DataLoader):
    def batch_load_fn(self, user_ids):
        # Batch fetch orders for all users
        orders = Order.objects.filter(user_id__in=user_ids)
        
        # Group by user_id
        orders_by_user = defaultdict(list)
        for order in orders:
            orders_by_user[order.user_id].append(order)
        
        return Promise.resolve([orders_by_user[user_id] for user_id in user_ids])

# Usage in resolver
order_loader = OrderLoader()

async def resolve_orders(user, info):
    return await order_loader.load(user.id)
```

### Solution 7: Caching

```python
# Cache frequently accessed related data
from django.core.cache import cache

def get_user_order_count(user_id):
    cache_key = f"user_{user_id}_order_count"
    count = cache.get(cache_key)
    
    if count is None:
        count = Order.objects.filter(user_id=user_id).count()
        cache.set(cache_key, count, timeout=300)  # 5 minutes
    
    return count
```

---

## Query Rewriting Techniques

### Technique 1: Replace SELECT * with Specific Columns

```sql
-- Bad
SELECT * FROM users WHERE id = 1;

-- Good
SELECT id, name, email, created_at FROM users WHERE id = 1;
-- Benefits: Less data transfer, better cache usage, covering index possible
```

### Technique 2: Use UNION ALL Instead of OR

```sql
-- Bad (OR prevents index usage sometimes)
SELECT * FROM orders WHERE status = 'pending' OR status = 'processing';

-- Good
SELECT * FROM orders WHERE status = 'pending'
UNION ALL
SELECT * FROM orders WHERE status = 'processing';

-- Better (use IN)
SELECT * FROM orders WHERE status IN ('pending', 'processing');
```

### Technique 3: Avoid Functions on Indexed Columns

```sql
-- Bad (function prevents index usage)
SELECT * FROM users WHERE LOWER(email) = 'test@example.com';

-- Good (if you don't have expression index)
SELECT * FROM users WHERE email = 'test@example.com';

-- Or create expression index
CREATE INDEX idx_users_email_lower ON users(LOWER(email));
```

### Technique 4: Use EXISTS Instead of IN for Subqueries

```sql
-- Slow (IN with subquery)
SELECT * FROM users 
WHERE id IN (SELECT user_id FROM orders WHERE total > 1000);

-- Fast (EXISTS)
SELECT * FROM users u
WHERE EXISTS (
    SELECT 1 FROM orders o 
    WHERE o.user_id = u.id AND o.total > 1000
);
```

### Technique 5: Use JOIN Instead of Correlated Subquery

```sql
-- Slow (correlated subquery)
SELECT u.*, 
    (SELECT COUNT(*) FROM orders o WHERE o.user_id = u.id) as order_count
FROM users u;

-- Fast (JOIN with GROUP BY)
SELECT u.*, COALESCE(o.order_count, 0) as order_count
FROM users u
LEFT JOIN (
    SELECT user_id, COUNT(*) as order_count 
    FROM orders 
    GROUP BY user_id
) o ON u.id = o.user_id;

-- Or use lateral join (PostgreSQL)
SELECT u.*, o.order_count
FROM users u
LEFT JOIN LATERAL (
    SELECT COUNT(*) as order_count 
    FROM orders o2 
    WHERE o2.user_id = u.id
) o ON true;
```

### Technique 6: Pagination Optimization

```sql
-- Bad (OFFSET gets slower as offset grows)
SELECT * FROM orders ORDER BY created_at DESC LIMIT 10 OFFSET 100000;

-- Good (keyset pagination / cursor-based)
SELECT * FROM orders 
WHERE created_at < '2024-01-15 10:30:00'
ORDER BY created_at DESC 
LIMIT 10;

-- Better (with tie-breaker)
SELECT * FROM orders 
WHERE (created_at, id) < ('2024-01-15 10:30:00', 12345)
ORDER BY created_at DESC, id DESC
LIMIT 10;
```

### Technique 7: Batch Operations

```sql
-- Bad (N individual inserts)
INSERT INTO logs (message) VALUES ('log1');
INSERT INTO logs (message) VALUES ('log2');
-- ... N times

-- Good (single batch insert)
INSERT INTO logs (message) VALUES 
    ('log1'), 
    ('log2'), 
    ('log3'),
    -- ...
    ('logN');

-- Bad (individual updates)
UPDATE users SET status = 'active' WHERE id = 1;
UPDATE users SET status = 'active' WHERE id = 2;

-- Good (single update with CASE)
UPDATE users SET status = CASE id
    WHEN 1 THEN 'active'
    WHEN 2 THEN 'active'
    -- ...
END
WHERE id IN (1, 2, ...);
```

### Technique 8: Materialized Views for Complex Aggregations

```sql
-- Create materialized view for expensive query
CREATE MATERIALIZED VIEW user_order_stats AS
SELECT 
    u.id as user_id,
    u.name,
    COUNT(o.id) as order_count,
    SUM(o.total) as total_spent,
    MAX(o.created_at) as last_order_date
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name;

-- Create index on materialized view
CREATE INDEX idx_user_stats_spent ON user_order_stats(total_spent DESC);

-- Query the view (fast!)
SELECT * FROM user_order_stats WHERE total_spent > 1000;

-- Refresh when needed
REFRESH MATERIALIZED VIEW CONCURRENTLY user_order_stats;
```

---

## Security Checklists

### Query Security Checklist

- [ ] **Parameterized Queries**: All user input uses parameterized queries
- [ ] **SQL Injection Prevention**: No string concatenation in SQL
- [ ] **Least Privilege**: Queries run with minimal required permissions
- [ ] **Sensitive Data**: PII columns excluded unless necessary
- [ ] **Query Timeouts**: Long-running queries have timeouts
- [ ] **Rate Limiting**: Query endpoints have rate limits
- [ ] **Audit Logging**: Sensitive queries are logged

### Index Security Checklist

- [ ] **No Sensitive Data in Index Names**: Index names don't reveal sensitive info
- [ ] **Index Encryption**: Encrypted columns use appropriate indexes
- [ ] **Access Control**: Index creation requires elevated privileges
- [ ] **Index Monitoring**: Unused indexes reviewed for data exposure

### Performance Security Checklist

- [ ] **Query Time Limits**: MAX_EXECUTION_TIME set appropriately
- [ ] **Resource Limits**: Connection pool limits configured
- [ ] **Denial of Service**: Complex queries require authentication
- [ ] **Data Exfiltration**: Large result sets require approval

---

## Quick Reference

### Index Decision Flowchart

```
Query Type?
├── Equality (=) → B-Tree
├── Range (>, <, BETWEEN) → B-Tree
├── Full-text search → GIN (PostgreSQL) / FULLTEXT (MySQL)
├── Array/JSONB operations → GIN
├── Pattern matching (LIKE 'text%') → B-Tree
├── Pattern matching (LIKE '%text%') → Trigram/GIN
└── Geospatial → GiST/SP-GiST
```

### Query Complexity Limits

| Metric | Warning | Critical |
|--------|---------|----------|
| Execution Time | > 100ms | > 1000ms |
| Rows Scanned | > 10,000 | > 100,000 |
| Buffer Reads | > 100 pages | > 1000 pages |
| Join Count | > 5 | > 10 |
| Memory Usage | > 10MB | > 100MB |

### PostgreSQL Optimization Settings

```sql
-- Statement timeout (prevent runaway queries)
SET statement_timeout = '30s';

-- Work memory (for sorts, joins)
SET work_mem = '64MB';

-- Parallel query settings
SET max_parallel_workers_per_gather = 4;
SET parallel_tuple_cost = 0.1;
```

---

*Last updated: 2026-04-08*
