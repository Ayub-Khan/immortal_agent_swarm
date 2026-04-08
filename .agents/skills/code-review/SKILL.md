---
name: code-review
description: |
  Perform comprehensive code reviews across multiple languages.
  Checks for security, performance, maintainability, and style.
  
  Use when: Reviewing code changes, Pull request review, Code quality assessment, Security audit.
---


# Code Review

Perform comprehensive code reviews across multiple languages with focus on security, performance, maintainability, and style.

## Overview

This skill provides a structured framework for conducting thorough code reviews. It covers multiple programming languages and review dimensions, ensuring consistent quality assessment across your codebase.

## When to Use

- Reviewing pull requests
- Security audit of code changes
- Performance optimization review
- Style and convention compliance check
- Architecture review
- Pre-commit quality gates
- Legacy code assessment

## Quick Start

### Basic Usage

```
# Provide code diff and language
language: python
review_focus: [security, performance, style]

code_diff: |
  def get_user_data(user_id):
      query = f"SELECT * FROM users WHERE id = {user_id}"
      return db.execute(query)
```

### Common Patterns

1. **Security-Focused Review**
   - Input validation checks
   - Authentication/authorization review
   - Secret detection
   - Injection vulnerability scan

2. **Performance Review**
   - Algorithm complexity analysis
   - Database query optimization
   - Resource leak detection
   - Caching strategy assessment

3. **Style Review**
   - Naming convention compliance
   - Code formatting
   - Documentation completeness
   - Import organization

## Review Checklists

### Security Checklist

| Check | Description | Severity |
|-------|-------------|----------|
| SQL Injection | Dynamic query construction | CRITICAL |
| XSS | Unescaped user input in output | CRITICAL |
| Authentication | Missing auth checks | CRITICAL |
| Authorization | Privilege escalation risks | CRITICAL |
| Secrets | Hardcoded credentials/tokens | CRITICAL |
| Path Traversal | Unsanitized file paths | HIGH |
| CSRF | Missing CSRF protection | HIGH |
| Input Validation | Missing/sanitization | HIGH |
| Dependencies | Known vulnerable packages | HIGH |
| Logging | Sensitive data in logs | MEDIUM |

### Performance Checklist

| Check | Description | Severity |
|-------|-------------|----------|
| N+1 Queries | Nested loop database calls | HIGH |
| Memory Leaks | Unreleased resources | HIGH |
| Algorithm Complexity | O(n²) or worse without reason | HIGH |
| Caching | Missing caching opportunities | MEDIUM |
| Lazy Loading | Unnecessary eager loading | MEDIUM |
| String Concatenation | Inefficient string building | LOW |
| Unused Imports | Dead code | LOW |

### Style Checklist

| Check | Description | Severity |
|-------|-------------|----------|
| Naming Conventions | PEP8, camelCase, etc. | MEDIUM |
| Function Length | >50 lines | MEDIUM |
| Line Length | >100 characters | LOW |
| Comments | Missing docstrings | LOW |
| Import Order | Ungrouped imports | LOW |
| Dead Code | Unused variables/functions | MEDIUM |

### Architecture Checklist

| Check | Description | Severity |
|-------|-------------|----------|
| Single Responsibility | Multiple concerns in one class | HIGH |
| Coupling | Tight coupling between modules | HIGH |
| Cohesion | Low cohesion within modules | MEDIUM |
| DRY Principle | Code duplication | MEDIUM |
| Design Patterns | Anti-patterns detected | MEDIUM |
| Abstraction Leakage | Implementation details exposed | MEDIUM |

### Django REST Framework Checklist

| Check | Description | Severity |
|-------|-------------|----------|
| SerializerMethodField Writable | `SerializerMethodField` used for a client-writable attribute | CRITICAL |
| Type-Aware Validation | Blanket validators on fields that have type-variant requirements | HIGH |
| Annotation Parity | Annotated `read_only` fields missing from create/update responses | HIGH |
| get_queryset Scope | `get_queryset()` filter unexpectedly narrows `retrieve`/`update`/`destroy` | HIGH |
| Docstring Drift | Queryset docstrings no longer match actual filters/ordering/annotations | MEDIUM |
| Related Serializer Divergence | Two serializers for the same model with incompatible field constraints | MEDIUM |

### Testing Checklist

| Check | Description | Severity |
|-------|-------------|----------|
| Test Coverage | Untested critical paths | HIGH |
| Edge Cases | Missing boundary tests | MEDIUM |
| Mock Usage | Inappropriate mocking | MEDIUM |
| Test Independence | Interdependent tests | MEDIUM |
| Assertion Quality | Weak assertions | LOW |

## Severity Levels

| Level | Description | Action Required |
|-------|-------------|-----------------|
| **CRITICAL** | Security vulnerability, data loss risk | Must fix before merge |
| **HIGH** | Performance issue, maintainability problem | Should fix before merge |
| **MEDIUM** | Style violation, minor optimization | Fix when convenient |
| **LOW** | Nitpick, suggestion | Optional |

## Language-Specific Guidelines

### Python
- Follow PEP 8 style guide
- Use type hints for function signatures
- Prefer list comprehensions over map/filter
- Use context managers for resource handling
- Check for mutable default arguments

### JavaScript/TypeScript
- Prefer const/let over var
- Use strict equality (===)
- Handle async/await errors
- Check for floating promises
- Validate TypeScript strict mode compliance

### Go
- Follow gofmt formatting
- Check error handling patterns
- Avoid unnecessary goroutines
- Verify context propagation
- Check for race conditions

### Rust
- Follow rustfmt formatting
- Check ownership and borrowing
- Verify unsafe block usage
- Check for unwrap/expect usage
- Validate lifetime annotations

### Java
- Follow Java naming conventions
- Check null pointer risks
- Verify resource closing
- Check for string concatenation in loops
- Validate exception handling

### C++
- Check memory management
- Verify RAII patterns
- Check for undefined behavior
- Validate smart pointer usage
- Check exception safety

### Ruby
- Follow Ruby style guide
- Check for nil safety
- Verify block usage patterns
- Check for monkey patching
- Validate metaprogramming usage

## Output Format

```json
{
  "issues": [
    {
      "severity": "CRITICAL|HIGH|MEDIUM|LOW",
      "category": "security|performance|style|bug",
      "line_number": 42,
      "description": "SQL injection vulnerability detected",
      "suggestion": "Use parameterized queries instead of string interpolation"
    }
  ],
  "summary": {
    "total_issues": 5,
    "critical_count": 1,
    "high_count": 2,
    "medium_count": 1,
    "low_count": 1,
    "recommendation": "Fix CRITICAL security issue before merge. Address HIGH priority items."
  }
}
```

## Advanced Usage

### Custom Review Focus

Adjust review depth by specifying focus areas:

```
review_focus: [security, architecture]
  # Deep security and architecture review
  # Skip style and performance checks

review_focus: [testing]
  # Focus only on test coverage and quality
```

### Review Comment Templates

**CRITICAL Security Issue:**
```
🚨 **CRITICAL: Security Vulnerability**

**Issue:** {description}

**Impact:** {security impact}

**Suggestion:**
```
{fixed_code}
```

**Must be fixed before merge.**
```

**HIGH Performance Issue:**
```
⚠️ **HIGH: Performance Issue**

**Issue:** {description}

**Current:** O(n²) complexity
**Suggested:** O(n) with {approach}

**Code suggestion:**
```
{optimized_code}
```
```

**MEDIUM Style Issue:**
```
💡 **MEDIUM: Style Improvement**

**Issue:** {description}

**Suggestion:** {improvement}
```

**LOW Nitpick:**
```
📝 **LOW: Suggestion**

Consider: {suggestion}
```

## Best Practices

1. **Always prioritize security issues** - CRITICAL security findings block merges
2. **Be constructive** - Frame feedback as learning opportunities
3. **Provide code examples** - Show the fix, don't just describe it
4. **Explain the "why"** - Help developers understand the reasoning
5. **Acknowledge trade-offs** - Not all issues need immediate fixing
6. **Focus on the code, not the author** - Keep feedback objective
7. **Use automated tools first** - Let linters catch style issues
8. **Review incrementally** - Large diffs should be broken down
9. **Follow up on fixes** - Verify critical issues are resolved
10. **Document patterns** - Update guidelines based on recurring issues

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Too many false positives | Narrow review_focus to specific categories |
| Missing context | Request full file context, not just diff |
| Language detection fails | Explicitly specify language parameter |
| Inconsistent severity | Calibrate against severity level definitions |
| Review takes too long | Split large diffs into smaller chunks |

---

*Last updated: 2026-04-08*
