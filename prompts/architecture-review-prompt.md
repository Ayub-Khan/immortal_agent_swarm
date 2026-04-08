# ARCHITECTURE REVIEW — 4-WAVE AGENT SWARM PROMPT

Use this for structured architecture assessments: reviewing existing design, evaluating proposals, planning major refactoring, or pre-implementation sign-off.

---

## YOUR MISSION
Execute the architecture review described in the user's message using the **`architecture-review`** skill. The skill fully defines the 4-wave protocol. Follow it exactly.

At a high level:
1. **Wave 1 — Current State Mapping** (3 agents): topology, code-level boundaries, operational posture
2. **Wave 2 — Requirements & Constraints** (3 agents): scale, risk/compliance, team/operational limits
3. **Wave 3 — Design Alternatives** (3 agents): competing approaches with objective evaluation
4. **Wave 4 — Risk Assessment & Roadmap** (3 agents): risk register, migration sequence, scorecard

**Use the user's message as the source of truth for the review target, scope, known concerns, and success criteria.** If anything is unclear, ask clarifying questions before spawning Wave 1.

**Always synthesize between waves. Always pass previous wave outputs forward.**

## PRE-FLIGHT CHECKLIST (MANDATORY)
1. Read your memory files: `identity.md`, `experiences.md`, `learnings.md`, `relationships.md`.
2. Read project context files from `.agents/agents/immortal-cto/context/`.
3. State: "Memory retrieved: YES. Initializing Agent Swarm."
4. If the review scope is unclear, use `AskUserQuestion` **before** spawning Wave 1.

## ARTIFACT NAMING CONVENTION
Write all wave documents to `@.agents/work/architecture_[topic_snake_name]/`:
- `wave_01_current_state.md`
- `wave_02_requirements.md`
- `wave_03_alternatives.md`
- `wave_04_roadmap.md`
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
- **ALWAYS enforce memory protocol:** "Read before start, update on complete."
- **EXACTLY 3 AGENTS PER WAVE.** No exceptions.
- **USE `AskUserQuestion`** whenever ambiguity could lead to wrong decisions.
- **YOU MUST USE `SearchWeb`** for synthesis validation after every wave.
- **Document everything.**
