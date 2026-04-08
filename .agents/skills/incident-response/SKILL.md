---
name: incident-response
description: |
  Execute a structured 4-wave incident response workflow for triage, root cause analysis, remediation, and post-incident review.
  Use when: (1) Production incidents or outages, (2) Critical bug investigation, (3) Security breaches or anomalies,
  (4) Performance degradations, (5) Data integrity failures.
---

# Incident Response

Execute a 4-wave incident response workflow with exactly 3 agents per wave. This is designed for time-sensitive, high-stakes problems where the goal is rapid containment, clear root cause identification, and durable prevention.

## Core Principles

- **Exactly 3 Parallel Sub-Agents Per Wave**: Parallel investigation accelerates time-to-resolution
- **Containment First**: Prioritize stopping the bleeding before perfect analysis
- **Evidence Over Theory**: Ground every claim in logs, metrics, code, or traces
- **Prevention as Deliverable**: The incident is not closed without actionable prevention measures

## The 4-Wave Workflow

### Wave 1: TRIAGE & EVIDENCE GATHERING

**Purpose**: Understand the symptoms, scope, and severity as fast as possible.

**Agents (3 parallel)**:
- **Agent 1**: Symptom mapper — identify what is broken, for whom, and since when
- **Agent 2**: Log & trace diver — extract relevant logs, metrics, error traces, and recent deployment history
- **Agent 3**: Scope & impact assessor — determine blast radius, affected users, data at risk, and business impact

**Synthesis**: Incident snapshot with confirmed symptoms, evidence links, severity classification, and initial containment recommendations.

**Output**: `wave_01_triage.md`

---

### Wave 2: ROOT CAUSE ANALYSIS

**Purpose**: Identify the underlying cause, not just the trigger.

**Agents (3 parallel)**:
- **Agent 1**: Code/path analyst — trace the failing execution path, recent changes, and related code dependencies
- **Agent 2**: Infrastructure & config analyst — examine deployment, infrastructure, configuration drift, and resource constraints
- **Agent 3**: Data & state analyst — investigate data corruption, race conditions, state inconsistency, or external system failures

Pass `wave_01_triage.md` to each agent.

**Synthesis**: Root cause statement with a clear chain of events, supporting evidence, and rejected hypotheses.

**Output**: `wave_02_root_cause.md`

---

### Wave 3: FIX & MITIGATION PLANNING

**Purpose**: Design immediate fixes, containment measures, and long-term prevention.

**Agents (3 parallel)**:
- **Agent 1**: Immediate fix designer — propose the shortest safe path to restore service or stop the issue
- **Agent 2**: Containment & rollback planner — design guardrails, feature flags, monitoring, and safe rollback procedures
- **Agent 3**: Prevention architect — identify systemic fixes (code, process, or infrastructure) to prevent recurrence

Pass `wave_01_triage.md` and `wave_02_root_cause.md` to each agent.

**Synthesis**: Prioritized action plan with immediate fixes, containment steps, and prevention roadmap.

**Output**: `wave_03_remediation.md`

---

### Wave 4: VERIFICATION & POST-INCIDENT REVIEW

**Purpose**: Confirm the fix works, assess for regressions, and document learnings.

**Agents (3 parallel)**:
- **Agent 1**: Fix verifier — validate that the fix resolves the issue without introducing new problems
- **Agent 2**: Regression & side-effect checker — search for similar vulnerabilities or related failure modes
- **Agent 3**: Post-incident reviewer — synthesize timeline, decisions, and learnings into a durable record

Pass all previous wave outputs to each agent.

**Synthesis**: Final incident report with verified fixes, risk of recurrence, and documented learnings.

**Output**: `wave_04_post_incident.md`

---

## Final Report

Read `wave_01` through `wave_04`. Write `final_report.md` with:
- Incident Summary (what happened, impact, severity)
- Timeline of Events
- Root Cause Analysis
- Actions Taken (immediate + preventive)
- Verification Results
- Lessons Learned
- Follow-Up Items (with owners if known)

---

## Best Practices

1. **Containment over perfection** — Fix the bleeding first, then do thorough analysis
2. **Preserve evidence** — Copy logs and traces before they rotate; note exact timestamps
3. **Challenge assumptions** — The obvious cause is often a symptom; dig one level deeper
4. **Document as you go** — Incident memory fades fast; write the timeline while it is fresh
5. **Close the loop** — Every incident must produce at least one concrete prevention action
