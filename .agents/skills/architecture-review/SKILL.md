---
name: architecture-review
description: |
  Execute a structured 4-wave architecture review workflow for assessing system design, identifying risks, and producing actionable recommendations.
  Use when: (1) Reviewing existing architecture quality, (2) Evaluating design proposals, (3) Planning major refactoring or migration,
  (4) Assessing technical debt, (5) Pre-implementation architecture sign-off.
---

# Architecture Review

Execute a 4-wave architecture review workflow with exactly 3 agents per wave. This produces a structured assessment with a quality scorecard, risk register, and remediation roadmap.

## Core Principles

- **Exactly 3 Parallel Sub-Agents Per Wave**: Multiple architectural lenses without coordination overhead
- **Evidence-Based Assessment**: Ground all ratings in direct codebase or documentation evidence
- **Actionable Output**: Every finding must map to a concrete recommendation or remediation step

## The 4-Wave Workflow

### Wave 1: CURRENT STATE MAPPING

**Purpose**: Build an accurate, evidence-based picture of the existing architecture.

**Agents (3 parallel)**:
- **Agent 1**: System topology mapper — identify services, modules, databases, integration points, and data flows
- **Agent 2**: Code-level architect — assess coupling, cohesion, boundaries, and code organization patterns
- **Agent 3**: Operational reviewer — evaluate deployment model, observability, security posture, and operational practices

**Synthesis**: Unified current-state document with architecture diagrams, boundary definitions, and identified hot spots.

**Output**: `wave_01_current_state.md`

---

### Wave 2: REQUIREMENTS & CONSTRAINTS

**Purpose**: Clarify what the architecture needs to support now and in the future.

**Agents (3 parallel)**:
- **Agent 1**: Scale & performance analyst — project traffic, latency, throughput, and data growth needs
- **Agent 2**: Risk & compliance reviewer — identify security, regulatory, and business continuity requirements
- **Agent 3**: Team & operational constraints analyst — assess team structure, skill sets, budget, and maintenance capacity

Pass `wave_01_current_state.md` to each agent.

**Synthesis**: Requirements and constraints document with priorities, non-negotiables, and flexibility zones.

**Output**: `wave_02_requirements.md`

---

### Wave 3: DESIGN ALTERNATIVES

**Purpose**: Evaluate multiple architectural approaches against the requirements.

**Agents (3 parallel)**:
- **Agent 1**: Option A advocate — design and defend one approach (e.g., evolution of current architecture)
- **Agent 2**: Option B advocate — design and defend a contrasting approach (e.g., re-architecture, new patterns)
- **Agent 3**: Evaluation framework architect — define scoring criteria and objectively assess both options against requirements

Pass `wave_01_current_state.md` and `wave_02_requirements.md` to each agent.

**Synthesis**: Comparative analysis with a recommended approach, clear rationale, and rejected alternatives documented.

**Output**: `wave_03_alternatives.md`

---

### Wave 4: RISK ASSESSMENT & ROADMAP

**Purpose**: Produce a concrete, sequenced plan to close gaps and realize the target architecture.

**Agents (3 parallel)**:
- **Agent 1**: Risk register builder — catalog risks by severity and likelihood, with mitigations
- **Agent 2**: Migration sequencer — break the path into phases with dependencies, checkpoints, and rollback plans
- **Agent 3**: Scorecard & metrics designer — define architecture health metrics and validation gates

Pass all previous wave outputs to each agent.

**Synthesis**: Final architecture review with scorecard, prioritized risk register, and phased remediation roadmap.

**Output**: `wave_04_roadmap.md`

---

## Final Report

Read `wave_01` through `wave_04`. Write `final_report.md` with:
- Executive Summary & Verdict
- Current State Assessment
- Requirements & Constraints
- Recommended Architecture & Rationale
- Risk Register (ranked)
- Remediation Roadmap (phased)
- Success Metrics & Validation Gates

---

## Best Practices

1. **Rate honestly** — An architecture review is only useful if it tells the truth about current-state weaknesses
2. **Ground claims in evidence** — Every score or risk rating should trace back to a specific file, dependency, or pattern
3. **Proportionate recommendations** — Match remediation ambition to team capacity and business urgency
4. **Preserve rejected alternatives** — Document why options were rejected; decisions often get revisited
5. **Make metrics measurable** — Avoid vanity metrics; define concrete thresholds for architecture health
