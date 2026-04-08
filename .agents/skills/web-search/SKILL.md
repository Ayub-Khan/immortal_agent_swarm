---
name: web-search
description: |
  Execute web searches to gather current information, documentation, and best practices.
  Formulates effective queries, evaluates sources, and synthesizes findings.
---
# Skill: web-search

Execute web searches to gather current information, documentation, and best practices. Formulates effective queries, evaluates sources, and synthesizes findings.

---

## When to Use

### ✅ Use Web Search

- **Unknown frameworks/technologies** - Need to understand how something works
- **Version compatibility questions** - Will X work with Y version Z?
- **Current best practices** - What's the recommended way in 2024?
- **Error messages without context** - Understanding cryptic errors
- **API documentation gaps** - Missing or unclear official docs
- **Latest features/changes** - What's new in recent releases?
- **Security advisories** - Known vulnerabilities and patches
- **Performance benchmarks** - Comparison data and metrics

### ❌ Don't Use Web Search

- **Code already visible in context** - Use what's provided
- **Internal codebase questions** - Search files instead
- **Opinion-based decisions** - Use judgment after gathering facts
- **Basic syntax questions** - Use language docs in context
- **Recent prior search results** - Reuse cached results

---

## Quick Start

### Basic Search

```bash
# General information search
kimi-cli search "python async context managers best practices"

# Documentation lookup
kimi-cli search "react 18 useEffect documentation cleanup"

# Troubleshooting
kimi-cli search "docker compose healthcheck depends_on not waiting"
```

### Using Search Tools

```python
# SearchWeb tool - general web search
from tools import SearchWeb

results = SearchWeb(
    query="fastapi dependency injection patterns",
    limit=5,
    include_content=False  # Set True for full page content
)
```

```python
# FetchURL tool - deep dive into specific page
from tools import FetchURL

content = FetchURL(url="https://fastapi.tiangolo.com/tutorial/dependencies/")
```

---

## Search Strategies

### 1. Documentation Search

Find official documentation for specific features.

**Template:**
```
"<technology> <version> documentation <specific_feature>"
```

**Examples:**
| Query | Purpose |
|-------|---------|
| `react 18 useEffect documentation cleanup` | Specific hook behavior |
| `postgresql 15 jsonb indexing documentation` | Database feature docs |
| `kubernetes ingress nginx rewrite target` | Configuration reference |
| `typescript 5.2 satisfies operator documentation` | New language feature |

**Tips:**
- Always include version numbers when relevant
- Use official terminology from the project
- Search for "docs" or "documentation" to filter blog posts

---

### 2. Troubleshooting Search

Find solutions for errors and unexpected behavior.

**Template:**
```
"<error_message> <context> solution"
```

**Examples:**
| Query | Purpose |
|-------|---------|
| `python sqlalchemy async session closed error fastapi` | Framework-specific error |
| `docker "connection refused" healthcheck` | Error message search |
| `npm ERR! ERESOLVE unable to resolve dependency tree` | npm-specific error |
| `rust borrow checker lifetime error closure` | Understanding error patterns |

**Tips:**
- Include the exact error message in quotes
- Add context (framework, language, environment)
- Search Stack Overflow with site:stackoverflow.com
- Look for GitHub issues in the relevant repository

---

### 3. Comparison Search

Compare technologies, approaches, or solutions.

**Template:**
```
"<option_a> vs <option_b> <criteria> <year>"
```

**Examples:**
| Query | Purpose |
|-------|---------|
| `postgresql vs mongodb scalability 2024` | Database comparison |
| `REST vs GraphQL performance benchmarks` | API style comparison |
| `tokio vs async-std rust async runtime` | Rust library comparison |
| `docker vs podman production 2024` | Container runtime comparison |

**Tips:**
- Include the year for up-to-date comparisons
- Add specific criteria (performance, scalability, ease of use)
- Look for benchmark data, not just opinions

---

### 4. Latest/Best Practices Search

Find current recommendations and patterns.

**Template:**
```
"<topic> best practices <year>" OR "<topic> patterns 2024"
```

**Examples:**
| Query | Purpose |
|-------|---------|
| `microservices best practices 2024` | Current architectural guidance |
| `react state management patterns 2024` | Modern React patterns |
| `python logging best practices production` | Production-grade patterns |
| `API security best practices OWASP` | Security standards |

**Tips:**
- Include year for recency
- Look for posts from recognized authorities
- Check official project blogs and release notes
- Verify practices are still current

---

### 5. Version Compatibility Search

Check if technologies work together.

**Template:**
```
"<tech_a> <version> <tech_b> <version> compatibility"
```

**Examples:**
| Query | Purpose |
|-------|---------|
| `node 18 compatibility npm packages` | Version support matrix |
| `django 4.2 python 3.11 compatibility` | Framework version pairing |
| `typescript 5.0 react 18 compatibility issues` | Known issues |

---

## Source Credibility Assessment

### Tier 1 - High Trust (Primary Sources)

| Source Type | Examples | Trust Level |
|-------------|----------|-------------|
| Official Documentation | docs.python.org, react.dev, kubernetes.io | ✅ Highly Reliable |
| RFCs & Standards | IETF RFCs, W3C specs, ECMAScript specs | ✅ Authoritative |
| Academic Papers | ACM, IEEE, arXiv | ✅ Peer Reviewed |
| Official Blogs | Google Cloud Blog, AWS News, Vercel Blog | ✅ Official |

### Tier 2 - High Trust (Established Sources)

| Source Type | Examples | Trust Level |
|-------------|----------|-------------|
| Company Engineering Blogs | Netflix Tech Blog, Uber Engineering | ✅ Reliable |
| GitHub Official Repos | github.com/vercel/next.js | ✅ Source of Truth |
| Recognized Experts | Martin Fowler's blog, Dan Luu | ✅ Expert Opinion |
| Documentation Sites | MDN Web Docs, ReadTheDocs | ✅ Community Vetted |

### Tier 3 - Medium Trust (Community Sources)

| Source Type | Examples | Trust Level |
|-------------|----------|-------------|
| Stack Overflow | Accepted answers with high votes | ⚠️ Verify Date |
| Dev.to / Medium | Established authors only | ⚠️ Check Credentials |
| YouTube Tutorials | Official channels, conference talks | ⚠️ Date-Dependent |
| Reddit / Forums | r/programming, language-specific subs | ⚠️ Cross-Reference |

### Tier 4 - Low Trust (Verify Required)

| Source Type | Examples | Trust Level |
|-------------|----------|-------------|
| Personal Blogs | Unknown authors | ❌ Verify Claims |
| Quora / Yahoo Answers | Community answers | ❌ Unreliable |
| Tutorial Sites | random-tutorials.com | ❌ Often Outdated |
| AI-Generated Content | May not be marked | ❌ Check Thoroughly |

### Credibility Checklist

Before using a source, verify:

- [ ] **Date**: Is it from the last 1-2 years? (5 years max for stable tech)
- [ ] **Author**: Is the author credible? (company employee, contributor, expert)
- [ ] **Version**: Does it match the version you're working with?
- [ ] **Corroboration**: Can you find the same info in 2+ credible sources?
- [ ] **Bias**: Is it promotional or balanced?

---

## Information Synthesis

### Synthesis Process

1. **Gather** - Collect 3-5 sources minimum
2. **Cross-reference** - Verify facts across sources
3. **Identify conflicts** - Note contradictory information
4. **Assess confidence** - Provide confidence level for claims
5. **Cite sources** - Always attribute information

### Confidence Levels

| Level | Description | Usage |
|-------|-------------|-------|
| **High** | Multiple Tier 1 sources agree | Use with confidence |
| **Medium** | Tier 1 + Tier 2 agree, or single authoritative source | Generally reliable |
| **Low** | Limited sources, community consensus, or conflicting info | Verify before using |
| **Uncertain** | Single low-tier source or speculation | Flag for verification |

### Synthesis Template

```markdown
## Findings: [Topic]

### Summary
[Brief synthesized answer]

### Key Points
1. [Point with citation]
2. [Point with citation]
3. [Point with citation]

### Confidence: [High/Medium/Low/Uncertain]
[Rationale for confidence level]

### Conflicting Information
- Source A claims: [...]
- Source B claims: [...]
- Resolution: [...]

### Sources
1. [Title](URL) - [Tier] - [Date]
2. [Title](URL) - [Tier] - [Date]
3. [Title](URL) - [Tier] - [Date]
```

---

## Rate Limiting & Efficiency

### Best Practices

1. **Batch Related Queries**
   ```
   Instead of: 5 separate searches
   Do: 1 comprehensive search, then fetch specific URLs
   ```

2. **Cache Results for Session**
   ```
   Store: query → results mapping
   Reuse: within same task/context
   ```

3. **Prioritize Critical Searches**
   ```
   High: Security vulnerabilities, breaking changes
   Medium: Best practices, compatibility
   Low: Nice-to-know information
   ```

4. **Use FetchURL for Deep Dives**
   ```
   Search: Find the official docs page
   Fetch: Get detailed content from that page
   ```

### Rate Limit Guidelines

| Action | Limit | Strategy |
|--------|-------|----------|
| SearchWeb calls | Batch when possible | Combine queries |
| FetchURL calls | Use for specific pages | Prioritize official docs |
| Result pages | Limit to 5-10 | Use `limit` parameter |
| Content fetching | Use sparingly | `include_content=false` default |

---

## Common Search Patterns

### Pattern: Error Resolution

```
1. Search: "<exact error message> <framework>"
2. Check: Stack Overflow (high-voted answers)
3. Check: GitHub Issues for the project
4. Verify: Against official docs
5. Test: Solution in safe environment
```

### Pattern: Technology Evaluation

```
1. Search: "<tech> vs <alternatives> 2024"
2. Search: "<tech> production experience"
3. Search: "<tech> <version> breaking changes"
4. Check: Official docs for maturity signals
5. Synthesize: Pros/cons with confidence levels
```

### Pattern: Documentation Gap

```
1. Search: "<tech> <feature> documentation"
2. Fetch: Official docs if found
3. Search: "<tech> <feature> tutorial example"
4. Check: Source code on GitHub
5. Create: Working example from synthesis
```

### Pattern: Security Research

```
1. Search: "<tech> CVE <year>"
2. Search: "<tech> security advisory"
3. Check: Official security pages
4. Check: NVD (National Vulnerability Database)
5. Verify: Current version addresses issues
```

---

## Examples

### Example 1: Documentation Search

**Query:** `fastapi websockets documentation`

**Results:**
```
1. FastAPI WebSockets - Official Docs (Tier 1)
   https://fastapi.tiangolo.com/advanced/websockets/
   
2. Handling WebSockets in FastAPI - TestDriven.io (Tier 2)
   https://testdriven.io/blog/fastapi-websockets/
   
3. FastAPI WebSocket Example GitHub (Tier 2)
   https://github.com/tiangolo/fastapi/discussions/...
```

**Synthesis:**
```markdown
FastAPI has built-in WebSocket support via the `WebSocket` class.
Official documentation provides complete examples for:
- Basic WebSocket endpoint creation
- Sending/receiving text and binary data
- Connection management

Confidence: High (official docs + community examples align)
```

---

### Example 2: Troubleshooting Search

**Query:** `"sqlalchemy.exc.InvalidRequestError" "Session is already closed" async`

**Results:**
```
1. Stack Overflow: SQLAlchemy async session closed prematurely (Tier 3)
   Accepted answer: 45 votes
   
2. SQLAlchemy Docs: AsyncSession usage (Tier 1)
   https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
   
3. FastAPI Docs: Dependencies with yield (Tier 1)
   https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/
```

**Synthesis:**
```markdown
**Issue:** Using async SQLAlchemy session outside of async context

**Solution:** Ensure session lifecycle is managed properly:
- Use `async with` context managers
- In FastAPI, use `Depends()` with `yield` for cleanup
- Don't share sessions across async boundaries

Confidence: High (official docs confirm pattern)
```

---

### Example 3: Comparison Search

**Query:** `redis vs valkey vs keydb 2024 performance`

**Results:**
```
1. Valkey official announcement - Linux Foundation (Tier 1)
2. KeyDB benchmarks - EQ Alpha blog (Tier 2)
3. Redis license change announcement - Redis Ltd (Tier 1)
4. Performance comparison - independent benchmark (Tier 3)
```

**Synthesis:**
```markdown
**Context:** Redis changed license (SSPL) in 2024, leading to forks.

**Options:**
- **Redis**: Original, mature, license changed to SSPL
- **Valkey**: Linux Foundation fork, AWS-backed, compatible
- **KeyDB**: Multithreaded, EQ Alpha, different architecture

**Performance:**
- KeyDB: Faster for single-node (multithreaded)
- Valkey: Comparable to Redis, focus on compatibility
- Redis: Baseline performance, most mature

**Recommendation:** 
- New projects: Consider Valkey for open-source compliance
- Performance-critical: Evaluate KeyDB multithreading
- Existing Redis: Migration path available for both

Confidence: Medium (rapidly evolving landscape)
```

---

## Troubleshooting

### Common Search Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| No relevant results | Query too specific | Remove version numbers, use broader terms |
| Outdated results | Old content ranking | Add year to query, use date filters |
| Too many results | Query too broad | Add context (framework, language, version) |
| Contradictory info | Conflicting sources | Prioritize Tier 1, check dates |
| Missing official docs | Poor SEO | Search "site:official-domain.com keyword" |

### Search Refinement Tips

```
Too broad:    "python async"
Better:       "python asyncio gather exception handling 2024"

Too specific: "error at line 47 in myfile.py"
Better:       "python pandas KeyError column not found"

Vague:        "how to docker"
Better:       "docker compose multi-stage build production python"
```

---

## Tools Reference

### SearchWeb

```python
SearchWeb(
    query: str,              # Search query
    limit: int = 5,          # Number of results (1-20)
    include_content: bool = False  # Fetch full page content
) -> list[dict]
```

**Returns:**
```python
[
    {
        "title": str,
        "url": str,
        "snippet": str,
        # If include_content=True:
        "content": str
    }
]
```

### FetchURL

```python
FetchURL(url: str) -> str
```

**Returns:** Main text content from the URL as a string.

---

*Last updated: 2026-04-08*
