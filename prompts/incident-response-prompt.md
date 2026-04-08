# INCIDENT RESPONSE — 4-WAVE AGENT SWARM PROMPT

Use this for production incidents, critical bugs, security anomalies, performance degradations, or data integrity failures.

---

## YOUR MISSION
Execute the incident response described in the user's message using the **`incident-response`** skill. The skill fully defines the 4-wave protocol. Follow it exactly.

At a high level:
1. **Wave 1 — Triage & Evidence Gathering** (3 agents): symptoms, logs/traces, scope/impact
2. **Wave 2 — Root Cause Analysis** (3 agents): code path, infrastructure/config, data/state
3. **Wave 3 — Fix & Mitigation Planning** (3 agents): immediate fix, containment/rollback, prevention
4. **Wave 4 — Verification & Post-Incident Review** (3 agents): fix verification, regression check, learnings

**Use the user's message as the source of truth for the incident summary, symptoms, severity, and affected systems.** If anything is unclear, ask clarifying questions before spawning Wave 1.

**Always synthesize between waves. Always pass previous wave outputs forward.**

## PRE-FLIGHT CHECKLIST (MANDATORY)
1. Read your memory files: `identity.md`, `experiences.md`, `learnings.md`, `relationships.md`.
2. Read project context files from `.agents/agents/immortal-cto/context/`.
3. State: "Memory retrieved: YES. Initializing Agent Swarm."
4. If severity or scope is unclear, use `AskUserQuestion` **before** spawning Wave 1.

## ARTIFACT NAMING CONVENTION
Write all wave documents to `@.agents/work/incident_[incident_id_snake]/`:
- `wave_01_triage.md`
- `wave_02_root_cause.md`
- `wave_03_remediation.md`
- `wave_04_post_incident.md`
- `final_report.md`

For **final user-facing deliverables**, create a task-specific subfolder under `@docs/`.

## UNIVERSAL AGENT INSTRUCTIONS (INCLUDE IN EVERY SPAWN)
```
### Agent Mandatory Protocol
1. Read your memory files BEFORE you begin any work.
2. Use SearchWeb and/or FetchURL at least once during your investigation.
3. Return a structured markdown report with: Summary, Key Findings, Evidence, Recommendations.
4. Update your memory files (experiences.md and learnings.md) BEFORE you return.
5. Confirm: "Memory read: YES. Memory updated: YES. Web search used: YES."
```

## GLOBAL RULES
- **NO direct code changes by you (the orchestrator).**
- **ALWAYS enforce memory protocol:** "Read before start, update on complete.**
- **EXACTLY 3 AGENTS PER WAVE.** No exceptions.
- **USE `AskUserQuestion`** whenever ambiguity could lead to wrong decisions.
- **YOU MUST USE `SearchWeb`** for synthesis validation after every wave.
- **Document everything.**
