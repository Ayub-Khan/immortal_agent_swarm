---
name: database-migration
description: |
  Zero-downtime database migrations, schema changes, and rollback planning.
  Covers Django migrations, safety patterns, and validation procedures.
  
  Use when: Database schema changes required, Zero-downtime migration needed, Migration rollback planning, Pre-migration safety assessment, Post-migration validation.
---


# Database Migration Skill

## Table of Contents

1. [Migration Types](#migration-types)
2. [Django Migrations](#django-migrations)
3. [Zero-Downtime Patterns](#zero-downtime-patterns)
4. [Safety Checklists](#safety-checklists)
5. [Rollback Strategies](#rollback-strategies)
6. [Validation Procedures](#validation-procedures)

---

## Migration Types

### Schema Migrations

Structure changes to the database schema.

```python
# Django - Adding a column with default
class Migration(migrations.Migration):
    dependencies = [
        ('app_name', '0001_initial'),
    ]
    
    operations = [
        migrations.AddField(
            model_name='user',
            name='status',
            field=models.CharField(
                max_length=20,
                default='active',  # Required for existing rows
            ),
        ),
    ]
```

### Data Migrations

Transform or migrate existing data.

```python
# Django - Data migration
from django.db import migrations


def backfill_status(apps, schema_editor):
    User = apps.get_model('app_name', 'User')
    User.objects.filter(created_at__lt='2024-01-01').update(status='legacy')


def reverse_status(apps, schema_editor):
    User = apps.get_model('app_name', 'User')
    User.objects.filter(status='legacy').update(status='active')


class Migration(migrations.Migration):
    dependencies = [
        ('app_name', '0002_add_status'),
    ]
    
    operations = [
        migrations.RunPython(backfill_status, reverse_status),
    ]
```

### Zero-Downtime Migrations

Changes that don't interrupt service availability.

---

## Django Migrations

### Essential Commands

```bash
# Generate migrations
python manage.py makemigrations

# Generate migrations for specific app
python manage.py makemigrations app_name

# Apply migrations
python manage.py migrate

# Apply migrations for specific app
python manage.py migrate app_name

# Show migration status
python manage.py showmigrations

# Show migration status for specific app
python manage.py showmigrations app_name

# View migration execution plan
python manage.py migrate --plan

# Fake a migration (mark as applied without running)
python manage.py migrate app_name 0001 --fake

# Rollback to specific migration
python manage.py migrate app_name 0001

# Squash migrations
python manage.py squashmigrations app_name 0001 0005

# Check for migration issues
python manage.py makemigrations --check --dry-run
```

### Migration Best Practices

```python
# 1. Always make migrations reversible
class Migration(migrations.Migration):
    dependencies = [
        ('app_name', '0001_initial'),
    ]
    
    operations = [
        migrations.RunPython(
            forward_migration,   # Required
            reverse_migration,   # Required for safety
        ),
    ]


# 2. Split large migrations into smaller ones
# Instead of one migration with 10 operations,
# Create 5 migrations with 2 operations each


# 3. Use separate migrations for schema and data
class Migration(migrations.Migration):
    # 0002_add_column.py - Schema only
    operations = [
        migrations.AddField(
            model_name='user',
            name='new_field',
            field=models.CharField(max_length=100, null=True),
        ),
    ]


class Migration(migrations.Migration):
    # 0003_backfill_data.py - Data only
    dependencies = [
        ('app_name', '0002_add_column'),
    ]
    operations = [
        migrations.RunPython(backfill_new_field, reverse_code),
    ]


# 4. Handle large tables carefully
class Migration(migrations.Migration):
    atomic = False  # Disable transaction for large tables
    
    operations = [
        migrations.AddIndex(
            model_name='largetable',
            index=models.Index(
                fields=['created_at'],
                name='idx_created_at',
            ),
        ),
    ]
```

### Squashing Migrations

```bash
# Squash migrations 0001 through 0005
python manage.py squashmigrations app_name 0001 0005

# Optimized - removes operations that cancel out
python manage.py squashmigrations app_name 0001 0005 --optimize
```

---

## Zero-Downtime Patterns

### Pattern 1: Expand-Contract

**Phase 1: Expand (Add new)**
```python
# Migration 1: Add new column (nullable)
migrations.AddField(
    model_name='user',
    name='email_new',
    field=models.EmailField(null=True),
)

# Application code: Write to both columns
class User(models.Model):
    email = models.EmailField()
    email_new = models.EmailField(null=True)
    
    def save(self, *args, **kwargs):
        self.email_new = self.email
        super().save(*args, **kwargs)
```

**Phase 2: Migrate (Backfill)**
```python
# Migration 2: Backfill new column
def backfill_email(apps, schema_editor):
    User = apps.get_model('app_name', 'User')
    User.objects.filter(email_new__isnull=True).update(
        email_new=F('email')
    )
```

**Phase 3: Switch (Read from new)**
```python
# Application code: Read from new, still write to both
@property
def email_display(self):
    return self.email_new or self.email
```

**Phase 4: Contract (Remove old)**
```python
# Migration 3: Remove old column
migrations.RemoveField(
    model_name='user',
    name='email',
)
migrations.RenameField(
    model_name='user',
    old_name='email_new',
    new_name='email',
)
```

### Pattern 2: Blue-Green Migration

```python
# Create new table alongside existing
class UserV2(models.Model):
    # New schema
    email = models.EmailField()
    status = models.CharField(max_length=20)
    
    class Meta:
        db_table = 'users_v2'

# Dual write in application
class User(models.Model):
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Sync to v2 table
        UserV2.objects.update_or_create(
            id=self.id,
            defaults={'email': self.email}
        )
```

### Pattern 3: Feature Flags

```python
# Check feature flag before using new schema
from waffle import switch_is_active

def get_user_email(user):
    if switch_is_active('use_new_email_field'):
        return user.email_new
    return user.email

# Migration runs only when flag is safe
if switch_is_active('migration_safe_to_run'):
    run_migration()
```

### Pattern 4: Backward Compatibility

```python
# Add field as nullable first
migrations.AddField(
    model_name='order',
    name='tracking_number',
    field=models.CharField(max_length=100, null=True, blank=True),
)

# Application handles both old and new
class Order(models.Model):
    tracking_number = models.CharField(max_length=100, null=True, blank=True)
    
    def get_tracking_info(self):
        # Works whether field is populated or not
        if self.tracking_number:
            return fetch_tracking(self.tracking_number)
        return None
```

---

## Safety Checklists

### Pre-Migration Checklist

- [ ] **Backup verified** - Database snapshot taken and tested
- [ ] **Migration tested** - Run on copy of production data
- [ ] **Downtime estimated** - Migration time calculated
- [ ] **Rollback tested** - Reverse migration works
- [ ] **Dependencies checked** - No circular dependencies
- [ ] **Lock contention assessed** - Long-running operations identified
- [ ] **Resource monitoring** - Disk space, I/O capacity checked
- [ ] **Maintenance window** - Low-traffic period scheduled
- [ ] **Team notified** - Stakeholders informed

### During Migration Checklist

- [ ] **Monitor logs** - Watch for errors
- [ ] **Check connection pool** - Ensure no exhaustion
- [ ] **Track progress** - For long migrations, monitor completion %
- [ ] **Have kill plan** - Know when and how to abort
- [ ] **Communication channel** - Team can reach you

### Post-Migration Checklist

- [ ] **Schema verified** - Tables/columns as expected
- [ ] **Application smoke tests** - Core flows work
- [ ] **Performance baseline** - Query times acceptable
- [ ] **Data integrity** - Row counts match, no null violations
- [ ] **Rollback artifacts** - Clean up temporary tables
- [ ] **Documentation** - Changes recorded

---

## Rollback Strategies

### Strategy 1: Reverse Migration

```bash
# Django - Rollback to specific migration
python manage.py migrate app_name 0002

# Then fix and re-migrate forward
```

### Strategy 2: Database Restore

```bash
# If reverse migration not possible
# 1. Stop application
# 2. Restore from backup
pg_restore -h localhost -U user -d database backup.sql

# 3. Restart application
```

### Strategy 3: Hot Rollback (Zero-Downtime)

```python
# Maintain both schemas during transition
# Rollback = switch application to old schema

# In application settings
USE_NEW_SCHEMA = False  # Toggle to rollback

# In code
if settings.USE_NEW_SCHEMA:
    return user.email_new
else:
    return user.email
```

### Rollback Decision Matrix

| Scenario | Action | Time |
|----------|--------|------|
| Migration failed, data unchanged | `migrate --fake` | Seconds |
| Migration failed, partial data | Reverse migration | Minutes |
| Data corruption detected | Restore from backup | Hours |
| Performance degraded | Feature flag off | Seconds |

---

## Validation Procedures

### Pre-Migration Validation

```python
# 1. Check for pending migrations
python manage.py makemigrations --check --dry-run

# 2. Validate migration syntax
python manage.py migrate --plan

# 3. Test on staging data
python manage.py migrate --database=staging

# 4. Verify no destructive operations
# Check migrations don't DROP critical columns
```

### Post-Migration Validation

```sql
-- 1. Schema verification
SELECT column_name, data_type 
FROM information_schema.columns 
WHERE table_name = 'users';

-- 2. Row count validation
SELECT COUNT(*) FROM users;

-- 3. Data integrity check
SELECT COUNT(*) FROM users 
WHERE new_required_field IS NULL;

-- 4. Index verification
SELECT indexname, indexdef 
FROM pg_indexes 
WHERE tablename = 'users';
```

### Automated Validation Script

```python
# validate_migration.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()

from django.db import connection
from django.apps import apps


def validate_migration():
    """Post-migration validation suite."""
    errors = []
    
    # 1. Check all models can be queried
    for model in apps.get_models():
        try:
            model.objects.first()
        except Exception as e:
            errors.append(f"{model.__name__}: {e}")
    
    # 2. Verify expected columns exist
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name = 'users'
        """)
        columns = [row[0] for row in cursor.fetchall()]
        
        expected = ['id', 'email', 'status', 'created_at']
        for col in expected:
            if col not in columns:
                errors.append(f"Missing column: {col}")
    
    # 3. Check foreign key constraints
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT tc.constraint_name, tc.table_name, kcu.column_name
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu 
                ON tc.constraint_name = kcu.constraint_name
            WHERE tc.constraint_type = 'FOREIGN KEY'
        """)
        fk_count = len(cursor.fetchall())
        print(f"Foreign keys: {fk_count}")
    
    if errors:
        print("VALIDATION FAILED:")
        for error in errors:
            print(f"  - {error}")
        return False
    
    print("VALIDATION PASSED")
    return True


if __name__ == '__main__':
    success = validate_migration()
    exit(0 if success else 1)
```

---

## Quick Reference

### Migration Sizing Guidelines

| Table Size | Operation | Strategy |
|------------|-----------|----------|
| < 10K rows | Any | Standard migration |
| 10K - 1M | Add column | Standard, default value |
| 10K - 1M | Index | `CONCURRENTLY` (PostgreSQL) |
| > 1M | Add column | Expand-contract pattern |
| > 1M | Index | Background index creation |
| > 10M | Schema change | Blue-green deployment |

### Lock Timeout Settings

```python
# settings.py - Prevent migration locks from hanging
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'OPTIONS': {
            'options': '-c lock_timeout=5s -c statement_timeout=60s'
        }
    }
}
```

### Concurrent Index Creation (PostgreSQL)

```python
from django.contrib.postgres.operations import AddIndexConcurrently

class Migration(migrations.Migration):
    atomic = False
    
    operations = [
        AddIndexConcurrently(
            model_name='largetable',
            index=models.Index(
                fields=['created_at'],
                name='idx_created_at',
            ),
        ),
    ]
```

---

*Last updated: 2026-04-08*
