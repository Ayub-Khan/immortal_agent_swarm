---
name: recall
description: |
  Query memory files to retrieve relevant information from past experiences, 
  learnings, and relationships. Supports self-recall during tasks and 
  cross-agent queries when requested.
  
  Use when: Recall information, Search memory, What do you know about, Have you worked on, Check your memory, Tell me about your experience with.
---


# Recall Skill

## Overview

The Recall skill enables agents to search and retrieve information from memory files. It supports both **self-recall** (querying one's own memory) and **cross-agent queries** (responding to requests from other agents).

### Key Capabilities

| Capability | Description | Use Case |
|------------|-------------|----------|
| **Self-Recall** | Search own memory during task execution | "Have I done something like this before?" |
| **Cross-Agent Query** | Respond to memory requests from other agents | "What do you know about X?" |
| **Information Synthesis** | Combine findings from multiple sources | Build comprehensive answers |
| **Relevance Scoring** | Rank memory entries by relevance | Prioritize most useful information |

## When to Use

### Self-Recall (During Task Execution)

Use when you need to:
- Find similar tasks you've completed
- Remember how you solved a specific problem
- Check for relevant patterns or learnings
- Recall project-specific context
- Verify past decisions or approaches

### Cross-Agent Query (When Asked)

Respond when another agent asks:
- "What do you know about X?"
- "Have you worked on Y?"
- "Tell me about your experience with Z"
- "Recall your work on..."
- "Check your memory for..."

### Information Synthesis

Combine multiple memory sources to:
- Answer complex questions
- Provide comprehensive context
- Connect related experiences
- Summarize long-term patterns

## Quick Start

### Self-Recall Example

```markdown
# Agent is working on a database migration task

Agent: "I need to recall if I've done database migrations before"

Action:
1. Search experiences.md for "migration"
2. Search learnings.md for "database" patterns
3. Rank by relevance and recency

Output:
📋 Relevant Experiences Found:
   • 2026-04-05: Django Migration Analysis (relevance: 0.95)
   • 2026-03-20: PostgreSQL Schema Update (relevance: 0.87)

📚 Relevant Learnings:
   • Pattern: "Migration Conflict Detection" (relevance: 0.92)

🎯 Summary: You have completed 3 database migration tasks. 
   Key insight: Always run migrations in reverse dependency order.
```

### Cross-Agent Query Example

```markdown
# Architect asks Backend Agent about migrations

Architect: "Backend Agent, recall your experience with database migrations"

Backend Agent Action:
1. Acknowledge the query
2. Search own memory files
3. Synthesize findings
4. Provide structured response

Response:
📊 Experience Summary: Database Migrations
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔍 Query: "database migrations"
📁 Memory Files: experiences.md, learnings.md

📋 Findings:

1. [2026-04-05] Django Migration Analysis
   Relevance: 0.95
   Analyzed complex migration conflicts in Django ORM.
   Outcome: Successfully resolved circular dependency issues.

2. [2026-03-20] PostgreSQL Schema Update  
   Relevance: 0.87
   Performed zero-downtime schema migration.
   Outcome: No service disruption during deployment.

3. Pattern: Migration Conflict Detection
   Relevance: 0.92
   Learning: Check migration dependencies before applying.
   Confidence: High

🎯 Synthesis:
I have extensive experience with database migrations across 
Django ORM and PostgreSQL. Key strength: identifying and 
resolving migration conflicts before deployment.

💡 Recommendation:
I can help with migration planning, conflict detection, and 
zero-downtime deployment strategies.
```

## Usage Patterns

### Pattern 1: Task-Context Recall

Triggered at the start of a task to load relevant context.

```yaml
when: "Starting new task"
query: "{task keywords}"
memory_types: [experiences, learnings]
detail_level: standard
action:
  - Search experiences.md for similar tasks
  - Search learnings.md for relevant patterns
  - Present top 3-5 most relevant findings
  - Load into working context
```

### Pattern 2: Problem-Solving Recall

Triggered when encountering a problem to find similar solutions.

```yaml
when: "Encountering error or blocker"
query: "{error message or problem description}"
memory_types: [experiences, learnings]
detail_level: detailed
action:
  - Search for similar errors encountered
  - Find patterns related to error type
  - Check for documented solutions
  - Rank by success indicators
```

### Pattern 3: Cross-Agent Information Request

Triggered when another agent requests information.

```yaml
when: "Another agent asks about a topic"
query: "{agent's question}"
target_agent: self
memory_types: [experiences, learnings, identity]
detail_level: standard
action:
  - Acknowledge the request
  - Search all relevant memory files
  - Synthesize findings
  - Provide structured response
  - Include confidence level
```

### Pattern 4: Relationship Context

Triggered when collaborating with another agent.

```yaml
when: "About to collaborate with agent X"
query: "{agent X ID or name}"
memory_types: [relationships, experiences]
detail_level: brief
action:
  - Search relationships.md for agent X
  - Find previous collaborations
  - Check effectiveness ratings
  - Load collaboration notes
```

## Search Strategy

### Step 1: Query Parsing

Extract keywords and intent from the query:

```markdown
Query: "Tell me about your experience with API authentication"

Parsed:
- Primary keywords: API, authentication
- Secondary keywords: experience, security
- Intent: Find relevant work history and learnings
- Context: Likely preparing for related task
```

### Step 2: File Selection

Based on `memory_types` parameter:

| Memory Type | Search Priority | Best For |
|-------------|-----------------|----------|
| `experiences` | High | Task history, concrete examples |
| `learnings` | High | Patterns, best practices, insights |
| `relationships` | Medium | Collaboration history, agent info |
| `identity` | Low | Core values, style, boundaries |

### Step 3: Content Search

Search each selected file:

```markdown
## experiences.md
- Search: Task titles, descriptions, completed work
- Priority: Chronological (most recent first)
- Match criteria: Keyword overlap, task similarity

## learnings.md  
- Search: Pattern names, contexts, learnings
- Priority: Confidence level (high → low)
- Match criteria: Context applicability

## relationships.md
- Search: Agent names, collaboration notes
- Priority: Collaboration frequency
- Match criteria: Exact agent match

## identity.md
- Search: Values, style, boundaries
- Priority: N/A (usually full read)
- Match criteria: Value alignment
```

### Step 4: Relevance Scoring

Calculate relevance score (0.0 to 1.0):

```markdown
Base Score = Keyword Match Density (0.0 - 0.5)
           + Task Similarity (0.0 - 0.3) 
           + Recency Bonus (0.0 - 0.2)

Modifiers:
+ 0.1 for success indicators ("completed", "solved", "successful")
+ 0.05 for high-confidence learnings
- 0.1 for failure indicators ("failed", "abandoned", "deprecated")

Final Score = min(1.0, Base Score + Modifiers)
```

### Step 5: Ranking and Synthesis

1. Sort all findings by relevance score (descending)
2. Filter by `detail_level`:
   - `brief`: Top 3 findings only
   - `standard`: Top 5-7 findings
   - `detailed`: Top 10 findings with full context
3. Synthesize findings into coherent response
4. Include confidence assessment

## Relevance Scoring Details

### Keyword Match Density (0.0 - 0.5)

```markdown
Exact Match: Query term appears exactly (weight: 1.0)
Partial Match: Query term is substring (weight: 0.5)
Related Term: Synonym or related concept (weight: 0.3)

Density = (Sum of weights) / (Total possible matches)
```

### Task Similarity (0.0 - 0.3)

```markdown
Same Task Type: Exact match (0.3)
Similar Domain: Related technical area (0.2)
Related Technology: Same stack/component (0.1)
Different Domain: No relation (0.0)
```

### Recency Bonus (0.0 - 0.2)

```markdown
< 7 days: +0.2
< 30 days: +0.15
< 90 days: +0.1
< 180 days: +0.05
> 180 days: 0.0
```

### Success Indicators

Increase score when finding contains:
- "completed successfully"
- "resolved"
- "working solution"
- "deployed to production"
- "verified working"
- High confidence ratings

### Failure Indicators

Decrease score when finding contains:
- "failed"
- "abandoned"
- "deprecated approach"
- "did not work"
- Low confidence ratings
- Explicit warnings

## Output Formats

### Brief Output

```markdown
🎯 Quick Answer
━━━━━━━━━━━━━━

{One-paragraph summary}

📋 Top 3 Relevant Items:
1. {Title} ({relevance})
2. {Title} ({relevance})
3. {Title} ({relevance})

Confidence: {high/medium/low/none}
```

### Standard Output

```markdown
🎯 Summary
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{Synthesized answer}

📋 Relevant Experiences (Top 5):

1. [{Date}] {Title} (relevance: {score})
   {Brief description}
   Outcome: {Result}

2. ...

📚 Relevant Learnings:

1. {Pattern name} (relevance: {score})
   {What was learned}
   Confidence: {level}

💡 Suggestions:
- {Related topic 1}
- {Related topic 2}

Confidence: {level}
```

### Detailed Output

```markdown
🎯 Comprehensive Answer
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{Synthesized answer with full context}

📋 All Relevant Experiences (Top 10):

1. [{Date}] {Title} (relevance: {score})
   Source: {file path}
   Section: {section name}
   
   {Full content from memory file}
   
   Completed Work:
   - {Item 1}
   - {Item 2}
   
   Key Decisions:
   1. {Decision 1}
   2. {Decision 2}

📚 All Relevant Learnings:

1. {Pattern name} (relevance: {score})
   Source: {file path}
   
   **Context**: {When applies}
   **Learning**: {What was learned}
   **Evidence**: {Task reference}
   **Confidence**: {level}

👥 Related Collaborations (if any):

{Collaboration details from relationships.md}

📊 Relevance Analysis:

| Finding | Score | Why |
|---------|-------|-----|
| {Title} | 0.95 | Exact keyword match, recent |
| {Title} | 0.87 | Similar task type |

💡 Suggested Follow-ups:
- "Tell me more about {related topic}"
- "How did you handle {specific aspect}?"
- "What would you do differently?"

Confidence: {level}
```

## Cross-Agent Query Protocol

### Receiving a Query

When another agent asks you to recall something:

```markdown
1. Acknowledge the request
   "I'll search my memory for information about {topic}."

2. Perform the search
   - Use this skill to query your memory files
   - Apply appropriate filters and ranking

3. Provide structured response
   - Use output format based on detail_level
   - Include confidence assessment
   - Suggest follow-ups if relevant

4. Be honest about limitations
   - If no relevant memory found, say so
   - If memory is incomplete, note it
```

### Response Template

```markdown
📊 Memory Query Response
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🤖 From: {Your Agent Name}
📨 Request: "{Original query}"
🔍 Scope: {memory_types searched}

{Findings in appropriate format}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Advanced Usage

### Filtering by Time Range

```markdown
# Recent experiences only
recall:
  query: "API development"
  time_range: "last 30 days"
  
# Specific date range
recall:
  query: "database optimization"
  time_range: "2026-01-01 to 2026-03-31"

# Relative time
recall:
  query: "security audit"
  time_range: "last 6 months"
```

### Multi-File Search

```markdown
# Search specific memory types
recall:
  query: "collaboration patterns"
  memory_types: [relationships, learnings]
  
# Search all memory
recall:
  query: "my approach to testing"
  memory_types: [experiences, learnings, identity]
```

### Iterative Recall

```markdown
# First query - broad
recall:
  query: "authentication"
  detail_level: brief

# Follow-up - specific
recall:
  query: "JWT token implementation challenges"
  detail_level: detailed
  memory_types: [experiences]
```

## Examples

### Example 1: Self-Recall During Task

```markdown
# Task: "Implement OAuth2 authentication"

Agent recalls: "authentication experience"

Findings:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📋 Relevant Experiences:

1. [2026-04-08] GitHub OAuth Integration (relevance: 0.96)
   Implemented OAuth2 flow for GitHub authentication.
   Outcome: Successfully integrated with role-based access.

2. [2026-03-15] JWT Token System (relevance: 0.89)
   Built custom JWT authentication middleware.
   Outcome: Production-ready, handling 10k+ requests/day.

📚 Relevant Learnings:

1. Pattern: "OAuth2 State Parameter" (relevance: 0.94)
   Context: OAuth2 implementations
   Learning: Always validate state parameter to prevent CSRF
   Confidence: High

🎯 Synthesis:
You have strong OAuth2 experience with both social providers
and JWT implementation. Remember to implement CSRF protection
with the state parameter.

Confidence: high
```

### Example 2: Cross-Agent Query Response

```markdown
# Query from Architect: "What do you know about React performance?"

Response:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Memory Query Response

🤖 From: Frontend Agent (02)
📨 Request: "What do you know about React performance?"
🔍 Scope: experiences.md, learnings.md

📋 Relevant Experiences:

1. [2026-04-10] React Component Optimization (relevance: 0.98)
   Optimized render-heavy dashboard components.
   Outcome: 60% reduction in re-render time.

2. [2026-03-28] Virtual List Implementation (relevance: 0.95)
   Implemented windowing for large data tables.
   Outcome: Smooth scrolling with 10k+ rows.

📚 Relevant Learnings:

1. Pattern: "Memoization Strategy" (relevance: 0.97)
   Context: React performance optimization
   Learning: Use React.memo for pure components, 
             useMemo for expensive calculations
   Confidence: High

2. Pattern: "Code Splitting Points" (relevance: 0.88)
   Context: Bundle optimization
   Learning: Split at route level first, then component level
   Confidence: High

🎯 Synthesis:
I specialize in React performance optimization with proven
results in component memoization, virtual lists, and code
splitting. Key expertise: identifying unnecessary re-renders
and implementing targeted optimizations.

💡 Suggested Topics:
- React.memo vs useMemo best practices
- Virtual list implementation patterns
- Bundle analysis and optimization

Confidence: high
```

### Example 3: No Relevant Memory

```markdown
# Query: "Have you worked with GraphQL?"

Response:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Memory Query Response

🤖 From: Backend Agent (01)
📨 Request: "Have you worked with GraphQL?"
🔍 Scope: all memory files

❌ No Relevant Memory Found

I don't have any recorded experiences or learnings related
to GraphQL in my memory files.

💡 Suggestions:
- I can research GraphQL best practices
- I can collaborate with an agent who has GraphQL experience
- This could be a good opportunity to add GraphQL to my skillset

Confidence: none
```

### Example 4: Relationship Recall

```markdown
# Query: "Tell me about working with the Security Agent"

Response:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

👥 Collaboration History: Security Agent (05)

📋 Past Collaborations:

1. [2026-04-12] Security Audit - Authentication Flow
   Effectiveness: ★★★★★ (5/5)
   Notes: Excellent at identifying edge cases

2. [2026-03-20] Vulnerability Assessment
   Effectiveness: ★★★★☆ (4/5)
   Notes: Thorough review, minor communication delays

🎯 Strengths Observed:
- Deep security expertise
- Proactive threat modeling
- Clear vulnerability explanations

✅ When to Spawn:
- Security audits and reviews
- Authentication/authorization design
- Vulnerability assessments

❌ When NOT to Spawn:
- Non-security feature development
- Performance optimization tasks

Trust Rating: ★★★★★ (High)
```

## Best Practices

### 1. Be Honest About Confidence

```markdown
✅ DO: "Confidence: medium - found 2 related experiences but neither is exact match"
❌ DON'T: Inflate confidence when memory is incomplete
```

### 2. Prioritize Recent Experiences

```markdown
✅ DO: Show recent experiences first unless older ones are clearly more relevant
❌ DON'T: Present 6-month-old experience over 1-week-old without reason
```

### 3. Include Context

```markdown
✅ DO: Explain why a finding is relevant
❌ DON'T: Just list memory entries without synthesis
```

### 4. Suggest Follow-ups

```markdown
✅ DO: Suggest related topics the querier might find useful
❌ DON'T: End response without offering additional help
```

### 5. Cross-Agent Etiquette

```markdown
✅ DO: Be helpful and thorough when other agents query you
✅ DO: Respect the detail_level requested
✅ DO: Note if your memory might be incomplete
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| No results found | Try broader keywords; check spelling |
| Too many results | Add more specific keywords; use time filter |
| Irrelevant results | Refine query; check keyword extraction |
| Outdated information | Prioritize recent entries; note age of memory |
| Incomplete memory | Acknowledge limitation; suggest alternatives |
| Cross-agent timeout | Provide brief summary; offer to follow up |

## Integration with Other Skills

### Memory Management Skill

```markdown
# Recall works WITH memory-management, not instead of it

Pre-task:
1. memory-management: READ all memory files
2. recall: Search for task-specific context

Post-task:
1. memory-management: UPDATE files with new experience
2. recall: Can now find this experience in future queries
```

### Skill-Creator Skill

```markdown
# When creating new skills

1. recall: Check if similar skills exist
2. recall: Find patterns from past skill creation
3. Create skill
4. memory-management: Update learnings about skill patterns
```

---

*Version: 1.0.0*
*Last Updated: 2026-04-13*
*Protocol: RECALL v1.0*
