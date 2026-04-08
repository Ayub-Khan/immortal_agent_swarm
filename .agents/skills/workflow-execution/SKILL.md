---
name: workflow-execution
description: |
  Execute the 5-wave Immortal Agent Swarm workflow for everyday development tasks.
  Handles wave coordination, parallel sub-agent spawning (3 per wave), synthesis, approval gating, and progress tracking.
  
  Use when: Starting new task, Executing workflow, Coordinating agents, Wave completion, Task breakdown, Spawning sub-agents, Synthesizing results.
---

# Workflow Execution

```mermaid
flowchart TD
    BEGIN([BEGIN]) --> W1[Wave 1: Research]
    W1 --> W2[Wave 2: Planning]
    W2 --> CHECKPOINT1{Plan approved?}
    CHECKPOINT1 -->|No| W2
    CHECKPOINT1 -->|Yes| W3[Wave 3: Implementation]
    W3 --> W4[Wave 4: Review]
    W4 --> CHECKPOINT2{Changes approved?}
    CHECKPOINT2 -->|No| W3
    CHECKPOINT2 -->|Yes| W5[Wave 5: Impact Verification]
    W5 --> PASSED{All clear?}
    PASSED -->|No| W3
    PASSED -->|Yes| END([END])
```

Execute the 5-wave everyday development workflow with proper coordination, parallel sub-agent execution (exactly 3 agents per wave), wave gating, synthesis, and approval checkpoints. Use this for features, bugs, refactors, migrations, and mixed implementation tasks.

## Overview

This skill orchestrates the complete agent swarm execution workflow. It provides structured coordination across 5 waves, manages parallel sub-agent execution (exactly 3 agents per wave), handles wave gating and synthesis, tracks progress, and manages error recovery.

**Core Principles:**
- **Exactly 3 Parallel Sub-Agents Per Wave**: Diverse coverage without coordination overhead
- **Wave Gating**: Complete → Synthesize → Proceed
- **Approval Checkpoints**: Pause for user approval after Wave 2 (Planning) and Wave 4 (Review)
- **Progress Tracking**: Real-time status of all agents and waves
- **Error Recovery**: Rollback and retry mechanisms

## When to Use

- Starting any new task that requires multi-agent coordination
- Executing complex tasks spanning multiple domains
- Coordinating parallel research across codebase areas
- Managing implementation with multiple specialists
- Running quality assurance with parallel reviewers
- Handling migration tasks with multiple components
- Any task requiring structured workflow execution

## Quick Start

### Basic Workflow Execution

```yaml
# Define task parameters
task:
  description: "Implement user authentication system"
  type: feature
  complexity: complex
  risk_tier: high
  checkpoint_required: true

workflow:
  waves: [research, planning, implementation, review, impact_verification]
  parallel_agents_per_wave: 3
```

### Minimal Execution (Research Task)

```yaml
task:
  description: "Research database migration patterns"
  type: research
  complexity: moderate
  risk_tier: low

workflow:
  waves: [research, planning]  # Stop after planning for user decision
  parallel_agents_per_wave: 3
```

## The 5-Wave Workflow

### Wave 1: RESEARCH

**Purpose**: Build a complete, evidence-based understanding of the problem space.

**Agents (3 parallel)**:
- **Agent 1**: Broad codebase exploration and relevant file mapping
- **Agent 2**: Domain-specific deep dive (backend/frontend/DevOps/DB/API)
- **Agent 3**: Pattern matching, architecture fit, and historical context

**Synthesis**: Unified picture of what we know, what we assume, and what needs to be decided.

**Output**: `wave_01_research.md`

**Wave 1 Gate**: ✅ Findings synthesized? → Proceed to Wave 2

---

### Wave 2: PLANNING

**Purpose**: Produce a detailed, sequenced plan with clear ownership and risk mitigation.

**Agents (3 parallel)**:
- **Agent 1**: Overall approach, boundaries, sequencing, and architecture
- **Agent 2**: Exact files, edit strategies, tests, and implementation mechanics
- **Agent 3**: Risk assessment, rollout strategy, rollback, and operational concerns

**Synthesis**: Complete implementation plan with approach, steps, file inventory, test plan, risk register, and rollout notes.

**Output**: `wave_02_plan.md`

**Approval Checkpoint**: **STOP for user approval.**
- If rejected → Return to Wave 2 with feedback
- If approved → Proceed to Wave 3

---

### Wave 3: IMPLEMENTATION

**Purpose**: Execute the approved plan. Make real changes to the codebase.

**Agents (3 parallel)**:
- **Agent 1**: Primary implementation work (core files and logic)
- **Agent 2**: Supporting implementation work (adjacent files, wiring, config)
- **Agent 3**: Continuous verification during implementation (tests, lint, type checks)

**Synthesis**: Document what was changed, what tests were added/updated, and any deviations from the plan.

**Output**: `wave_03_implement.md`

**Wave 3 Gate**: ✅ Implementation complete and integrated? → Proceed to Wave 4

---

### Wave 4: REVIEW

**Purpose**: Critically evaluate the implementation for quality, correctness, and completeness.

**Agents (3 parallel)**:
- **Agent 1**: Code quality, maintainability, and structural correctness
- **Agent 2**: Test coverage, edge cases, and behavioral verification
- **Agent 3**: Security, performance, and operational readiness

**Synthesis**: Review summary with specific findings, file references, and recommended fixes.

**Output**: `wave_04_review.md`

**Approval Checkpoint**: **STOP for user approval on review findings.**
- User decides which findings must be fixed
- Spawn fix agents for approved fixes
- Update implementation and review artifacts
- If user approves → Proceed to Wave 5

---

### Wave 5: IMPACT VERIFICATION

**Purpose**: Ensure the changes have not introduced negative side effects anywhere else in the system.

**Agents (3 parallel)**:
- **Agent 1**: Integration and contract verification (APIs, schemas, events)
- **Agent 2**: Regression detection (tests, build, type checks, fragile areas)
- **Agent 3**: Cross-system impact analysis (downstream consumers, deployment, user-facing regressions)

**Synthesis**: Impact report documenting what was checked, what passed, and any side effects found.

**Output**: `wave_05_impact.md`

**Wave 5 Gate**: ✅ All clear? → Deliver final report. If issues found → Return to Wave 3 or Wave 4 with targeted fixes.

---

## Final Report

Read `wave_01` through `wave_05`. Write `final_report.md` with:
- Executive Summary
- What Changed (files + behavior)
- Decisions Made & Why
- Test / Verification Results
- Review Findings & Their Disposition
- Impact Verification Results
- Any Remaining Risks or Follow-Up Work

---

## Progress Tracking

### Progress Data Structure

```yaml
progress_tracking:
  workflow:
    task_id: "unique-task-id"
    status: [not_started | in_progress | paused | completed | failed]
    current_wave: "{wave_name}"
    started_at: "2026-04-08T10:00:00Z"
    estimated_completion: "2026-04-08T16:00:00Z"
    
  waves:
    research:
      status: completed
      agents_spawned: 3
      completed_at: "2026-04-08T10:45:00Z"
      output: "wave_01_research.md"
      
    planning:
      status: paused
      agents_spawned: 3
      checkpoint: "awaiting_user_approval"
      output: "wave_02_plan.md"
      
    implementation:
      status: not_started
      
    review:
      status: not_started
      
    impact_verification:
      status: not_started
```

---

## Error Handling and Rollback

### Error Types and Responses

| Error Type | Detection | Response | Escalation |
|------------|-----------|----------|------------|
| Agent Timeout | 2x time estimate | Spawn replacement agent | If 2+ timeouts |
| Agent Error | Error output | Retry with clarifications | If retry fails |
| Dependency Failure | Blocked status | Resolve dependency | If external |
| Quality Failure | Validation fails | Return to Wave 3/4 | If systematic |
| Checkpoint Rejection | User feedback | Revise and resubmit | Auto |
| Impact Found | Wave 5 detects regression | Return to Wave 3/4 with target | Auto |

### Rollback Procedures

```yaml
rollback:
  trigger:
    - wave_completion_failure
    - quality_gate_failure
    - checkpoint_rejection
    - impact_verification_failure
    
  procedure:
    1. halt_current_work
    2. document_failure_reason
    3. determine_rollback_scope:
        - current_wave_only: "if isolated failure"
        - previous_wave: "if implementation/review gap"
        - full_restart: "if fundamental misunderstanding"
    4. notify_all_agents
    5. clear_or_preserve_work:
        - preserve: "reusable artifacts"
        - clear: "failed approaches"
    6. restart_from_wave:
        - with_revised_plan: true
        - with_additional_guidance: true
    7. update_estimates
```

---

## Synthesis Protocol

### Synthesis Process

```yaml
synthesis:
  input:
    - agent_outputs: [output_1, output_2, output_3]
    
  process:
    1. collect_all_outputs
    2. identify_contradictions
    3. resolve_conflicts:
        - evidence_based: "prefer data-backed conclusion"
        - expertise_based: "defer to specialist"
        - stakeholder_input: "when provided"
    4. merge_complementary_findings
    5. identify_gaps
    6. generate_unified_output
    7. document_decision_rationale
    
  output:
    - unified_document
    - decision_log
    - gap_list (if any)
    - confidence_level: [high | medium | low]
```

---

## Best Practices

### 1. Always Use Exactly 3 Parallel Agents

- **Exactly 3**: Ensures diverse perspectives without coordination overhead
- **No exceptions**: Even simple tasks run 3 agents; they just scope their work proportionally

### 2. Always Synthesize Before Proceeding

- Never skip synthesis between waves
- Document synthesis decisions
- Maintain decision rationale

### 3. Respect Approval Checkpoints

- After Wave 2 (Planning): Always present the plan and wait for user approval
- After Wave 4 (Review): Always present findings and wait for user approval on fixes
- Do not proceed past checkpoints without explicit user consent

### 4. Update Memory Religiously

- All agents must confirm memory operations
- Synthesize learnings across agents
- Archive completed work properly

### 5. Handle Errors Gracefully

- Don't panic on agent failure
- Rollback strategically to the appropriate wave
- Preserve reusable work

---

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Agents conflicting | Different interpretations | Synthesis with explicit conflict resolution |
| Wave taking too long | Underestimated complexity | Reassess, adjust scope |
| Quality gate failures | Insufficient validation | Return to Wave 3/4 with clearer criteria |
| Checkpoint rejection | Misalignment with expectations | Revise with explicit stakeholder feedback |
| Memory protocol violations | Missing enforcement | Add explicit memory requirements to spawn |
| Synthesis deadlock | Equal evidence for opposing views | Escalate to parent with options |
| Agent timeout | Complexity underestimated | Extend time, simplify scope, or add support |

---

## Example: Complete Workflow Execution

```yaml
# Task Definition
task:
  id: "AUTH-2026-001"
  description: "Implement JWT-based authentication with refresh tokens"
  type: feature
  complexity: complex
  risk_tier: high
  checkpoint_required: true

# Execution Log
execution:
  wave_1_research:
    started: "10:00"
    agents_spawned: [researcher, backend-developer, backend-architect]
    synthesis_completed: "10:45"
    output: "wave_01_research.md"
    gate: "✅ PASSED"
    
  wave_2_planning:
    started: "10:45"
    agents_spawned: [backend-architect, backend-developer, devops-architect]
    synthesis_completed: "12:00"
    checkpoint_submitted: "12:00"
    checkpoint_approved: "12:30"
    output: "wave_02_plan.md"
    gate: "✅ APPROVED"
    
  wave_3_implementation:
    started: "12:30"
    agents_spawned: [backend-developer, frontend-developer, qa-automation]
    execution_completed: "15:30"
    output: "wave_03_implement.md"
    gate: "✅ COMPLETED"
    
  wave_4_review:
    started: "15:30"
    agents_spawned: [code-quality-architect, qa-architect, backend-architect]
    issues_found: 2
    issues_fixed: 2
    checkpoint_approved: "17:00"
    output: "wave_04_review.md"
    gate: "✅ APPROVED"
    
  wave_5_impact:
    started: "17:00"
    agents_spawned: [backend-developer, qa-automation, backend-architect]
    output: "wave_05_impact.md"
    gate: "✅ ALL CLEAR"
    
  final_report:
    completed: "17:30"
    output: "final_report.md"
    
# Final Status
deliverables:
  - "JWT authentication service"
  - "Refresh token mechanism"
  - "API endpoints (3)"
  - "Unit tests (45)"
  - "Integration tests (12)"
  - "Security documentation"
  
metrics:
  total_time: "7h 30m"
  vs_estimate: "-30m"
  quality_score: "A"
  agent_utilization: "95%"
```

---

## Resources

### Related Skills
- `utility/git-workflow` - For version control during execution
- `utility/code-review` - For Wave 4 review
- `utility/testing-strategy` - For test planning and verification
- `utility/documentation-generation` - For deliverable documentation

### Reference Documents
- `AGENTS.md` - Project agent instructions
- `.agents/agents/immortal-cto/agent.yaml` - Subagent registry
- `.agents/agents/immortal-cto/subagents/memory/` - Memory locations
- `prompts/everyday-development-prompt.md` - Orchestrator prompt template

---

*Last updated: 2026-04-19*
