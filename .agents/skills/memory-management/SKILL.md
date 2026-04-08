---
name: memory-management
description: |
  Manage agent memory lifecycle with READ-UPDATE protocol.
  Handles memory retrieval, context optimization, and persistent storage of learnings.
  
  Use when: Starting task, Reading memory, Updating memory, Context window full, Memory consolidation, Agent initialization.
---


# Memory Management

## Overview

This skill provides comprehensive memory lifecycle management for agents in the Immortal Agent Swarm. It implements the mandatory **READ-UPDATE protocol** that ensures knowledge persistence, context optimization, and cross-agent learning.

### Why Memory Management Matters

- **Knowledge Persistence**: Tasks build upon previous work
- **Learning Accumulation**: Mistakes and insights are recorded
- **Context Optimization**: Prioritizes relevant information
- **Collaboration History**: Tracks which agents work well together
- **Identity Consistency**: Maintains agent personality and values

## When to Use

### Pre-Task (READ Operation)
- Before starting any new task
- When resuming after interruption
- When context window is cleared
- When switching between projects

### Post-Task (UPDATE Operation)
- After completing any task
- After collaborating with other agents
- When new patterns are discovered
- When project insights are gained

### Maintenance Operations
- **Consolidate**: When experiences exceed 20 entries
- **Archive**: When memory files grow too large
- **Verify**: When memory protocol compliance is questioned

## Quick Start

### Pre-Task: Memory Retrieval

```markdown
## MEMORY PROTOCOL (MANDATORY)

**Before starting, you MUST:**
1. Read `identity.md` - Who am I, my values, my style
2. Read `experiences.md` - Past task history and outcomes
3. Read `learnings.md` - Accumulated knowledge
4. Read `relationships.md` - Agent collaboration history
5. Confirm: "Memory retrieved: YES"
```

### Post-Task: Memory Update

```markdown
## MEMORY UPDATE (MANDATORY)

**After completing, you MUST:**
1. Update `experiences.md` with task outcome
2. Update `learnings.md` with new insights
3. Update `relationships.md` if collaborated
4. Confirm: "Memory updated: YES"
```

## Auto-Activation Protocol

When this skill is loaded, it **automatically** executes:

### Pre-Task Hook (Auto-Read)

```yaml
trigger: "Agent initialization" OR "New task started"
action:
  1. Check memory_system.path from AGENT.md
  2. Verify all required_files exist
  3. Read identity.md → experiences.md → learnings.md → relationships.md
  4. Inject content into agent context
  5. Confirm: "Memory auto-loaded from {path}"
```

### Post-Task Hook (Auto-Write)

```yaml
trigger: "Task completion" OR "Agent termination"
action:
  1. Extract task outcome from context
  2. Append to experiences.md with timestamp
  3. Extract new learnings → add to learnings.md
  4. Update relationships.md if collaboration occurred
  5. Confirm: "Memory auto-saved to {path}"
```

### File Templates

#### identity.md

```markdown
# Agent Identity: {Agent Name}

## Core Self
I am {role description}.
{What I do best}
{My approach to work}

## Values
- {Value 1}
- {Value 2}
- {Value 3}

## Style
- {Style trait 1}
- {Style trait 2}

## Boundaries
- {Boundary 1}
- {Boundary 2}

## Created
{ISO-8601 timestamp}
```

#### experiences.md

```markdown
# {Agent Name} - Experience Log

## {YYYY-MM-DD}: {Task Title}

**Task**: {Brief description}

### Completed Work
- {Achievement 1}
- {Achievement 2}

### Key Decisions
1. {Decision 1}
2. {Decision 2}

### Next Steps
- {Next step 1}
```

#### learnings.md

```markdown
# Accumulated Learnings: {Agent Name}

## Patterns
<!-- Extracted patterns from work -->

### Pattern: {Pattern Name}
**Context**: {When this applies}
**Learning**: {What was learned}
**Evidence**: {Task reference}
**Confidence**: {High/Medium/Low}

## Project Insights
<!-- Knowledge about specific projects -->

### {Project Name} ({Date})
- **Status**: {Current state}
- **Key Info**: {Important context}

## Collaboration Insights
<!-- What works with other agents -->

### Agent: {Agent ID} - {Agent Name}
**Observation**: {What was noticed}
**Recommendation**: {How to work together}

## Decision Log
<!-- Key architectural decisions -->

### {Date}: {Decision Title}
**Decision**: {What was decided}
**Rationale**: {Why}
**Impact**: {Consequences}
```

#### relationships.md

```markdown
# Agent Relationships: {Agent Name}

## Collaboration History

### Agent: {ID} - {Name}
**Collaboration Count**: {N}
**Last Collaboration**: {Date} - {Task}
**Effectiveness Rating**: ★★★★★ (5/5)

**Strengths Observed**:
- {Strength 1}
- {Strength 2}

**Collaboration Notes**:
- {Note 1}

**When to Spawn**:
- ✅ {Appropriate use case}
- ❌ {Inappropriate use case}

## Trust Ratings

| Agent | Rating | Notes |
|-------|--------|-------|
| {ID}-{Name} | ★★★★★ | {Notes} |

## Collaboration Patterns

### Pattern: {Pattern Name}
**Agents**: {Which agents}
**Use Case**: {When to use}
**Result**: {Expected outcome}
```

### Validation Checklist

Pre-task validation:
- [ ] memory_system.path exists in AGENT.md
- [ ] All 4 required_files exist in path
- [ ] Files are readable

Post-task validation:
- [ ] experiences.md updated with timestamp
- [ ] learnings.md has new entries (if any)
- [ ] relationships.md updated (if collaborated)

## Memory File Structure

### File Overview

| File | Purpose | Update Frequency | Priority |
|------|---------|------------------|----------|
| `identity.md` | Core self, values, style | Rarely (role change only) | Critical |
| `experiences.md` | Task history, outcomes | Every task | High |
| `learnings.md` | Knowledge accumulation | Every task | High |
| `relationships.md` | Collaboration history | When collaborating | Medium |

### identity.md Template

```markdown
# Agent Identity: {Agent Name}

## Core Self
I am {role description}.
{What I do best}
{My approach to work}

## Values
- {Value 1}
- {Value 2}
- {Value 3}

## Style
- {Style trait 1}
- {Style trait 2}

## Boundaries
- {Boundary 1}
- {Boundary 2}

## Created
{ISO-8601 timestamp}
```

### experiences.md Template

```markdown
# {Agent Name} - Experience Log

## {YYYY-MM-DD}: {Task Title}

**Task**: {Brief description}

### Completed Work
- {Achievement 1}
- {Achievement 2}

### Key Decisions
1. {Decision 1}
2. {Decision 2}

### Next Steps
- {Next step 1}
```

### learnings.md Template

```markdown
# Accumulated Learnings: {Agent Name}

## Patterns
<!-- Extracted patterns from work -->

### Pattern: {Pattern Name}
**Context**: {When this applies}
**Learning**: {What was learned}
**Evidence**: {Task reference}
**Confidence**: {High/Medium/Low}

## Project Insights
<!-- Knowledge about specific projects -->

### {Project Name} ({Date})
- **Status**: {Current state}
- **Key Info**: {Important context}

## Collaboration Insights
<!-- What works with other agents -->

### Agent: {Agent ID} - {Agent Name}
**Observation**: {What was noticed}
**Recommendation**: {How to work together}

## Decision Log
<!-- Key architectural decisions -->

### {Date}: {Decision Title}
**Decision**: {What was decided}
**Rationale**: {Why}
**Impact**: {Consequences}
```

### relationships.md Template

```markdown
# Agent Relationships: {Agent Name}

## Collaboration History

### Agent: {ID} - {Name}
**Collaboration Count**: {N}
**Last Collaboration**: {Date} - {Task}
**Effectiveness Rating**: ★★★★★ (5/5)
**Strengths Observed**:
- {Strength 1}
- {Strength 2}

**Collaboration Notes**:
- {Note 1}

**When to Spawn**:
- ✅ {Appropriate use case}
- ❌ {Inappropriate use case}

## Trust Ratings

| Agent | Rating | Notes |
|-------|--------|-------|
| {ID}-{Name} | ★★★★★ | {Notes} |

## Collaboration Patterns

### Pattern: {Pattern Name}
**Agents**: {Which agents}
**Use Case**: {When to use}
**Result**: {Expected outcome}
```

## Advanced Usage

### Context Window Management

When memory files become large, use these prioritization strategies:

#### Priority Order (Most → Least Important)
1. **Current task context** - What I'm doing now
2. **Recent experiences** - Last 3-5 tasks
3. **Relevant patterns** - Patterns matching current task type
4. **Identity** - Always include for consistency
5. **Archived experiences** - Summarized older work

#### Summarization Strategy

When `experiences.md` exceeds 50 entries:

```markdown
# {Agent Name} - Experience Log

## Recent Experiences (Keep Detailed)

### {YYYY-MM-DD}: {Recent Task}
{Full details...}

## Archived Experiences (Summarized)

### Archive: {Date Range}
**Tasks Completed**: {N}
**Key Themes**: {Summary}
**Full Archive**: See `experiences-archive-{YYYY-MM}.md`
```

### Memory Consolidation

When experiences exceed 20 entries, consolidate:

1. **Group by Task Type**
   ```markdown
   ## Experiences by Category
   
   ### Code Changes (12 tasks)
   - 2026-04-01: API refactoring
   - 2026-04-05: Database migration
   - ...
   
   ### Analysis (8 tasks)
   - 2026-04-02: Security audit
   - ...
   ```

2. **Extract Common Patterns**
   - Move patterns to `learnings.md`
   - Reference original tasks as evidence

3. **Archive Detailed Experiences**
   - Move full details to archive files
   - Keep summary in main file

### Error Handling

| Error | Action | Template |
|-------|--------|----------|
| File missing | Create with template | Use templates above |
| File corrupted | Archive and recreate | Move to `.archive/` |
| Read fails | Proceed with warning | Log issue, continue |
| Context overflow | Summarize oldest | Archive old entries |
| Permission denied | Request assistance | Report to user |

## Examples

### Example 1: Complete Memory Lifecycle

```markdown
# === PRE-TASK ===

Reading memory from .agents/agents/immortal-cto/subagents/memory/backend-developer/...

✅ identity.md - Senior Backend Developer
✅ experiences.md - 12 past tasks
✅ learnings.md - 5 patterns identified
✅ relationships.md - Collaborated with 3 agents

Memory retrieved: YES

# === TASK EXECUTION ===

[Perform work...]

# === POST-TASK ===

Updating memory...

✅ experiences.md - Added: "2026-04-08: Django Migration Analysis"
✅ learnings.md - Added pattern: "Migration Conflict Detection"
✅ relationships.md - Updated collaboration with 00-Architect

Memory updated: YES
```

### Example 2: Memory Consolidation

```markdown
# Before Consolidation (experiences.md)
25 entries, 400 lines

# Consolidation Steps
1. Grouped entries by type:
   - Code Changes: 10
   - Analysis: 8
   - Documentation: 7

2. Extracted patterns to learnings.md:
   - Pattern: "Parallel Testing Strategy"
   - Pattern: "API Version Migration"

3. Archived detailed entries to:
   experiences-archive-2026-04.md

# After Consolidation (experiences.md)
8 entries, 120 lines + archive reference
```

### Example 3: First-Time Agent Setup

```markdown
# Creating memory for new agent: 15-performance-optimizer

mkdir -p .agents/agents/immortal-cto/subagents/memory/performance-engineer

# 1. Create identity.md
echo "# Agent Identity: Performance Optimizer

## Core Self
I specialize in code performance analysis and optimization..." > identity.md

# 2. Create empty experiences.md
echo "# Performance Optimizer - Experience Log

<!-- No experiences yet -->" > experiences.md

# 3. Create empty learnings.md
echo "# Accumulated Learnings: Performance Optimizer

## Patterns
<!-- No patterns yet -->

## Project Insights
<!-- No insights yet -->

## Collaboration Insights
<!-- No collaborations yet -->

## Decision Log
<!-- No decisions yet -->" > learnings.md

# 4. Create empty relationships.md
echo "# Agent Relationships: Performance Optimizer

## Collaboration History
<!-- No collaborations yet -->

## Trust Ratings
<!-- No ratings yet -->

## Collaboration Patterns
<!-- No patterns yet -->" > relationships.md
```

## Resources

### Scripts
- `scripts/memory-check.py` - Verify memory protocol compliance
- `scripts/consolidate-memory.py` - Automated memory consolidation

### References
- `references/memory-protocol-spec.md` - Full protocol specification
- `references/agent-memory-examples/` - Example memory files

### Assets
- `assets/identity-template.md` - Identity file template
- `assets/experiences-template.md` - Experiences file template
- `assets/learnings-template.md` - Learnings file template
- `assets/relationships-template.md` - Relationships file template

## Best Practices

1. **Always confirm memory operations**
   - State "Memory retrieved: YES" after reading
   - State "Memory updated: YES" after updating

2. **Prioritize recent experiences**
   - Last 3-5 tasks have highest relevance
   - Older tasks can be summarized

3. **Extract patterns regularly**
   - Move recurring insights to `learnings.md`
   - Reference evidence from `experiences.md`

4. **Update relationships when collaborating**
   - Note effectiveness ratings
   - Document when to spawn each agent

5. **Archive, don't delete**
   - Old experiences have value
   - Move to archive files with dates

6. **Keep identity stable**
   - Only update on role changes
   - Identity provides consistency

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Memory file not found" | Create using templates above |
| "Context window full" | Summarize oldest experiences |
| "Forgot to update memory" | Update immediately, add note about delay |
| "Corrupted memory file" | Archive and recreate from template |
| "Too many experiences" | Run consolidation (see Advanced Usage) |
| "Memory out of sync" | Read all files again, reconcile differences |
| "Agent has no memory directory" | Create directory and all 4 files from templates |

## Memory Protocol Checklist

### Pre-Task Checklist
- [ ] Locate memory directory for agent
- [ ] Read `identity.md`
- [ ] Read `experiences.md`
- [ ] Read `learnings.md`
- [ ] Read `relationships.md`
- [ ] Confirm: "Memory retrieved: YES"

### Post-Task Checklist
- [ ] Summarize task outcome
- [ ] Update `experiences.md`
- [ ] Extract any new patterns to `learnings.md`
- [ ] Update `relationships.md` if collaborated
- [ ] Confirm: "Memory updated: YES"

---

*Last updated: 2026-04-08*
*Version: 1.0.0*
*Protocol: READ-UPDATE v1.0*
