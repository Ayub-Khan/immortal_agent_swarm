---
name: skill-orchestration
description: |
  Master the art of combining, sequencing, and orchestrating multiple skills 
  for complex tasks. Guides agents on when to use which skill, how to chain 
  skills together, and how to delegate skill execution to sub-agents.
  
  Use when: Which skill should I use?, Combine skills, Skill sequence, Delegate to specialist, Multi-skill task, Skill selection, Chain skills, Skill orchestration, Skill coordination.
---


# Skill Orchestration (Meta-Skill)

Master the art of combining, sequencing, and orchestrating multiple skills for complex tasks. This meta-skill teaches you how to be a skill conductor - selecting the right skills, chaining them effectively, and delegating to specialist agents when needed.

## Overview

This is a **meta-skill** - it teaches you how to use other skills effectively. Think of it as the conductor's baton for the Immortal Agent Swarm's skill orchestra.

### Why Skill Orchestration Matters

- **Right Tool for the Job**: Avoid using the wrong skill for a task
- **Efficiency**: Chain skills to maximize output quality
- **Parallelization**: Run independent skills simultaneously
- **Delegation**: Spawn specialists when you lack proficiency
- **Quality Gates**: Use skills as checkpoints in workflows

## Quick Reference: Skill Selection Matrix

Match task keywords to skill triggers:

| Task Contains | Primary Skill | Supporting Skills |
|--------------|---------------|-------------------|
| "security issue", "vulnerability" | code-review (security focus) | security-hardening |
| "optimize query", "slow performance" | database-design | performance-optimization |
| "new feature", "implement" | work-management → backend-development + frontend-development |
| "test coverage", "testing strategy" | testing-strategy | code-review |
| "documentation", "README" | documentation-generation | fact-checking |
| "deploy", "CI/CD", "pipeline" | git-workflow | DevOps skills |
| "research", "investigate" | web-search | fact-checking |
| "migration", "upgrade version" | version-migration | testing-strategy |
| "review code", "PR review" | code-review | testing-strategy |
| "refactor", "restructure" | backend-development | code-review |

## Skill Proficiency Rules

### When to Use a Skill Directly

Use a skill **directly** when:
- Your proficiency ≥ 0.8 for that skill
- The task is within your core domain
- No specialist agent has significantly higher proficiency

### When to Spawn a Specialist

Spawn a specialist agent when:
- Your proficiency < 0.8 for required skill
- Task requires 0.9+ proficiency
- Task is complex and benefits from dedicated focus
- Quality is critical (production code, security, etc.)

### When to Use Multi-Agent Delegation

Use **3 parallel agents** when:
- Task complexity is "complex" or "epic"
- Multiple domains are involved (frontend + backend + database)
- Cross-validation is needed (code + security + testing)
- Timeline is critical

## Skill Chaining Patterns

### Pattern 1: Sequential Chain (A → B → C)

Output of A is input to B. Linear dependency.

```
work-management → backend-development → code-review → testing-strategy
     ↓                    ↓                   ↓                ↓
  Task plan         Implementation      Validation      Test plan
```

**Use When**: Each step depends on previous output
**Example**: Building a new API endpoint

```yaml
chain:
  - skill: work-management
    output: task_breakdown
    
  - skill: backend-development
    input: task_breakdown.backend_tasks
    output: implementation
    
  - skill: code-review
    input: implementation.code
    output: review_report
    
  - skill: testing-strategy
    input: [implementation.code, review_report]
    output: test_plan
```

### Pattern 2: Parallel Chain (A + B + C)

Independent skills, results merged.

```
               ┌─ frontend-development ─┐
work-management ─┼─ backend-development ─┼→ synthesis → code-review
               └─ api-design ──────────┘
```

**Use When**: Components can be developed independently
**Example**: Full-stack feature implementation

```yaml
parallel_wave:
  phase: "Implementation"
  skills:
    - backend-development
    - frontend-development
    - api-design
  merge_strategy: "synthesize_with_architect"
  next: code-review
```

### Pattern 3: Hybrid Chain (A + B) → C → (D + E)

Mix of parallel and sequential.

```
(backend-development + database-design) → api-design → (testing-strategy + documentation-generation)
```

**Use When**: Multiple phases with different parallelization needs
**Example**: Complete feature with tests and docs

```yaml
hybrid_chain:
  phase_1:
    parallel: [backend-development, database-design]
    merge_into: api-design
  phase_2:
    sequential: api-design
  phase_3:
    parallel: [testing-strategy, documentation-generation]
```

### Pattern 4: Gate Pattern (A → [B if condition])

Conditional skill activation.

```
code-review → [security-hardening if security issues found]
            → [performance-optimization if performance issues found]
            → [refactoring if architecture issues found]
```

**Use When**: Skills triggered by findings
**Example**: Review with conditional remediation

```yaml
gated_chain:
  base: code-review
  gates:
    - condition: "security_issues.count > 0"
      skill: security-hardening
    - condition: "performance_issues.severity == 'HIGH'"
      skill: performance-optimization
```

## Execution Strategies

### Sequential Execution

```
Skill A (complete) → Skill B (complete) → Skill C (complete)
```

- **Best for**: Tight dependencies, quality gates
- **Time**: Sum of all skill durations
- **Risk**: Low (each step validated)

### Parallel Execution

```
Skill A ─┐
Skill B ─┼→ Merge → Skill C
Skill C ─┘
```

- **Best for**: Independent domains
- **Time**: Max(skill durations) + merge overhead
- **Risk**: Medium (merge conflicts possible)

### Hybrid Execution

```
(Phase 1: A + B) → (Phase 2: C) → (Phase 3: D + E)
```

- **Best for**: Complex multi-phase tasks
- **Time**: Varies by phase
- **Risk**: Managed by phase gates

### Delegated Execution

```
Parent Agent: Orchestrates
├─ Sub-Agent 1: Skill A (0.9 proficiency)
├─ Sub-Agent 2: Skill B (0.9 proficiency)
└─ Sub-Agent 3: Skill C (0.9 proficiency)
```

- **Best for**: Skills you lack proficiency in
- **Time**: Coordination overhead + parallel execution
- **Risk**: Low (specialists assigned)

## Skill Combination Recipes

### Recipe 1: New Feature Development

```yaml
feature_development:
  phase_1_planning:
    - work-management: "Break down into subtasks"
    
  phase_2_design:
    parallel:
      - backend-development: "Design data models"
      - api-design: "Design API contracts"
      - frontend-development: "Design UI components"
      
  phase_3_implementation:
    parallel:
      - backend-development: "Implement API"
      - frontend-development: "Implement UI"
      
  phase_4_validation:
    sequential:
      - code-review: "Review all code"
      - testing-strategy: "Design test plan"
      - security-hardening: "Security review"
      
  phase_5_delivery:
    - documentation-generation: "Update docs"
    - git-workflow: "Create PR, merge"
```

### Recipe 2: Security Audit

```yaml
security_audit:
  phase_1_discovery:
    - web-search: "Latest vulnerabilities"
    
  phase_2_analysis:
    parallel:
      - code-review: "Security focus"
      - backend-development: "Check auth implementations"
      - database-design: "Check query safety"
      
  phase_3_remediation:
    gated:
      base: code-review
      if_issues_found:
        - security-hardening: "Fix vulnerabilities"
        - testing-strategy: "Add security tests"
        
  phase_4_verification:
    - code-review: "Re-review fixes"
    - documentation-generation: "Document security measures"
```

### Recipe 3: Performance Optimization

```yaml
performance_optimization:
  phase_1_analysis:
    - backend-development: "Profile code"
    - database-design: "Analyze queries"
    
  phase_2_identification:
    - code-review: "Performance focus"
    
  phase_3_optimization:
    gated:
      - database-design: "Optimize queries"
      - backend-development: "Optimize code"
      - cache-strategy: "Implement caching"
      
  phase_4_validation:
    - testing-strategy: "Performance tests"
    - code-review: "Verify optimizations"
```

### Recipe 4: Technical Documentation

```yaml
documentation:
  phase_1_research:
    - web-search: "Best practices"
    - fact-checking: "Verify technical accuracy"
    
  phase_2_generation:
    parallel:
      - documentation-generation: "Create docs"
      - code-review: "Review code examples"
      
  phase_3_validation:
    - fact-checking: "Verify all claims"
    - code-review: "Test all examples"
```

### Recipe 5: Legacy Modernization

```yaml
modernization:
  phase_1_assessment:
    - legacy-modernization: "Assess current state"
    - version-migration: "Check dependencies"
    
  phase_2_planning:
    - work-management: "Migration plan"
    - testing-strategy: "Regression test plan"
    
  phase_3_migration:
    parallel:
      - version-migration: "Upgrade dependencies"
      - backend-development: "Update code"
      - database-migration: "Update schema"
      
  phase_4_validation:
    - testing-strategy: "Run all tests"
    - code-review: "Review changes"
```

## Delegation Decision Tree

```
What is your proficiency in the required skill?
├── < 0.6 → SPAWN specialist agent
├── 0.6-0.7 → Consider spawning OR use with caution
├── 0.8-0.9 → Use directly for most tasks
└── 0.9-1.0 → Use directly, can mentor others

Is the task complex (multiple skills needed)?
├── YES → Use 3-parallel-agent pattern
└── NO → Can handle directly

Is quality critical (production, security)?
├── YES → Spawn specialist even if proficient
└── NO → Use own proficiency

Is timeline tight?
├── YES → Parallel delegation
└── NO → Can work sequentially
```

## Anti-Patterns (AVOID)

### ❌ Wrong Skill for Task

```yaml
# BAD: Using backend-development for UI design
task: "Design user interface for dashboard"
wrong_skill: backend-development  # ❌ Wrong domain

# GOOD: Use correct domain skill
correct_skill: frontend-development  # ✅ Correct domain
```

### ❌ Over-Chaining (Max 5 Skills)

```yaml
# BAD: Too many sequential skills
chain:
  - skill_a → skill_b → skill_c → skill_d → skill_e → skill_f  # ❌ 6 skills!

# GOOD: Consolidate or parallelize
chain:
  - [skill_a + skill_b] → skill_c → [skill_d + skill_e]  # ✅ Max 3 in sequence
```

### ❌ Ignoring Proficiency

```yaml
# BAD: Using skill below proficiency threshold
my_proficiency: 0.4
task: "Design database schema"
skills_used: [database-design]  # ❌ Should spawn specialist

# GOOD: Delegate when below threshold
delegation: "Spawn 08-Database specialist"  # ✅ Proper delegation
```

### ❌ No Skill Dependencies

```yaml
# BAD: Running skills in wrong order
parallel:
  - testing-strategy  # ❌ Needs implementation first!
  - backend-development

# GOOD: Respect dependencies
sequential:
  - backend-development  # ✅ Implementation first
  - testing-strategy     # ✅ Then testing
```

### ❌ Ignoring Skill Outputs

```yaml
# BAD: Not using skill output
steps:
  - code-review  # Output ignored!
  - deploy       # May deploy bad code!

# GOOD: Use output as gate
steps:
  - code-review:
      gate: "critical_count == 0"  # ✅ Block if issues
  - deploy
```

## Skill Selection Framework

### Step 1: Task Decomposition

Break the task into sub-tasks:

```yaml
task: "Build user authentication system"
sub_tasks:
  - "Design database schema for users"
  - "Implement authentication API"
  - "Create login UI"
  - "Write tests"
  - "Document API"
```

### Step 2: Skill Mapping

Map each sub-task to skills:

```yaml
sub_task_skills:
  "Design database schema": database-design
  "Implement authentication API": backend-development
  "Create login UI": frontend-development
  "Write tests": testing-strategy
  "Document API": documentation-generation
```

### Step 3: Proficiency Check

Check your proficiency for each skill:

```yaml
proficiency_check:
  database-design: 0.7 → "Consider spawning 08-Database"
  backend-development: 0.9 → "Use directly"
  frontend-development: 0.6 → "Spawn 02-Frontend"
  testing-strategy: 0.8 → "Use directly"
  documentation-generation: 0.85 → "Use directly"
```

### Step 4: Strategy Selection

Choose execution strategy:

```yaml
strategy: hybrid
rationale: |
  Database schema blocks backend development.
  Frontend can be done in parallel with backend.
  Testing and docs come after implementation.
```

### Step 5: Execution Plan

```yaml
execution_plan:
  wave_1:
    parallel:
      - skill: database-design
        assign_to: "08-Database (spawned)"
      - skill: frontend-development
        assign_to: "02-Frontend (spawned)"
        
  wave_2:
    depends_on: [database-design]
    skill: backend-development
    assign_to: "Self (0.9 proficiency)"
    
  wave_3:
    parallel:
      - skill: testing-strategy
      - skill: documentation-generation
```

## Proficiency-Based Decision Matrix

| Your Proficiency | Task Complexity | Recommendation |
|-----------------|-----------------|----------------|
| 0.9-1.0 | Any | Use directly, can delegate for parallelization |
| 0.8-0.9 | Simple/Moderate | Use directly |
| 0.8-0.9 | Complex | Use directly with checkpoint |
| 0.6-0.8 | Simple | Use with caution, verify output |
| 0.6-0.8 | Moderate+ | Spawn specialist |
| < 0.6 | Any | Always spawn specialist |

## Complex Task Examples

### Example 1: E-commerce Platform Build

```yaml
task: "Build e-commerce checkout system"
complexity: epic
skills_needed: [backend, frontend, database, security, testing]

orchestration:
  phase_1_requirements:
    skills: [work-management]
    output: "Detailed task breakdown"
    
  phase_2_design:
    parallel:
      - database-design: "Order, Cart, Payment tables"
      - api-design: "Checkout API specification"
      - frontend-development: "Checkout UI mockups"
      - security-hardening: "Payment security requirements"
    synthesis: "Unified design document"
    checkpoint: true
    
  phase_3_implementation:
    wave_1:
      parallel:
        - backend-development: "Core checkout API"
        - frontend-development: "Checkout UI components"
    wave_2:
      - backend-development: "Payment integration"
    wave_3:
      - frontend-development: "Payment UI integration"
      
  phase_4_validation:
    parallel:
      - code-review: "Full codebase review"
      - testing-strategy: "E2E checkout tests"
      - security-hardening: "Payment security audit"
      
  phase_5_delivery:
    skills: [documentation-generation, git-workflow]
```

### Example 2: Database Migration with Zero Downtime

```yaml
task: "Migrate to new database schema with zero downtime"
complexity: complex
risk: high

orchestration:
  phase_1_planning:
    skills: [database-migration, work-management]
    output: "Migration plan with rollback strategy"
    checkpoint: true
    
  phase_2_preparation:
    parallel:
      - testing-strategy: "Migration test plan"
      - backend-development: "Dual-write implementation"
    
  phase_3_migration:
    sequential:
      - database-migration: "Schema changes"
      - backend-development: "Code updates"
      - testing-strategy: "Validation tests"
    checkpoint: true
    
  phase_4_cleanup:
    skills: [database-migration]
```

### Example 3: Security Incident Response

```yaml
task: "Respond to security vulnerability report"
complexity: complex
urgency: critical

orchestration:
  phase_1_assessment:
    parallel:
      - web-search: "CVE details"
      - code-review: "Vulnerability identification"
      - fact-checking: "Verify report accuracy"
      
  phase_2_remediation:
    urgent: true
    sequential:
      - security-hardening: "Patch vulnerability"
      - testing-strategy: "Regression tests"
      - code-review: "Verify fix"
      
  phase_3_follow_up:
    parallel:
      - documentation-generation: "Incident report"
      - testing-strategy: "Add security tests"
```

## Quick Decision Checklist

Before starting any task:

- [ ] What skills are needed for this task?
- [ ] What is my proficiency in each skill?
- [ ] Should I use skills directly or delegate?
- [ ] What is the optimal execution order?
- [ ] Which skills can run in parallel?
- [ ] Are there any quality gates needed?
- [ ] What is the maximum chain length (keep ≤ 5)?

## Best Practices

### DO ✅

- ✅ Check your proficiency before using a skill
- ✅ Use the skill with highest proficiency match
- ✅ Chain skills when outputs feed into inputs
- ✅ Run independent skills in parallel
- ✅ Use checkpoints for complex multi-phase tasks
- ✅ Spawn specialists when proficiency < 0.8
- ✅ Limit skill chains to maximum 5 skills
- ✅ Document your skill orchestration decisions
- ✅ Synthesize outputs from parallel skills
- ✅ Respect skill dependencies

### DON'T ❌

- ❌ Use a skill with proficiency < 0.6 without delegation
- ❌ Chain more than 5 skills sequentially
- ❌ Ignore skill outputs (especially code-review findings)
- ❌ Run dependent skills in parallel
- ❌ Skip proficiency checks
- ❌ Forget to update memory after skill usage
- ❌ Use wrong-domain skills for tasks
- ❌ Ignore anti-patterns

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Skill output not usable | Wrong skill selected | Re-evaluate skill selection matrix |
| Task taking too long | Over-sequencing | Identify parallel opportunities |
| Poor quality output | Low proficiency | Spawn specialist agent |
| Conflicting skill outputs | Poor synthesis | Use 00-Architect for synthesis |
| Missing dependencies | Wrong order | Reorder skill chain |
| Context window overflow | Too many skills | Break into phases, consolidate |
| Skill not found | Typo or missing | Check skill registry |

## Related Skills

- **workflow-execution** - For 16-step agent swarm workflows
- **work-management** - For task decomposition before skill selection
- **memory-management** - For READ-UPDATE protocol between skill usage
- **delegation** - For spawning specialist agents

---

*Last updated: 2026-04-08*
*Version: 1.0.0*
*Proficiency: 0.9 (Universal)*
