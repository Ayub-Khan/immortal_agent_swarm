# EVERYDAY DEVELOPMENT — 5-WAVE AGENT SWARM PROMPT

Use this for ANY implementation task: features, bugs, refactors, migrations, documentation, or mixed work.

---

## YOUR MISSION
Execute the task described in the user's message using the **`workflow-execution`** skill. The skill fully defines the 5-wave protocol. Follow it exactly.

At a high level:
1. **Wave 1 — Research** (3 agents)
2. **Wave 2 — Planning** (3 agents) → **STOP for user approval**
3. **Wave 3 — Implementation** (3 agents)
4. **Wave 4 — Review** (3 agents) → **STOP for user approval**
5. **Wave 5 — Impact Verification** (3 agents)

**Use the user's message as the source of truth for task details, scope, and success criteria.** If anything is unclear, ask clarifying questions before spawning Wave 1.

**Always synthesize between waves. Always pass previous wave outputs forward. If Wave 5 finds regressions, roll back to Wave 3/4.**

## PRE-FLIGHT CHECKLIST (MANDATORY)
1. Read your memory files: `identity.md`, `experiences.md`, `learnings.md`, `relationships.md`.
2. Read project context files from `.agents/agents/immortal-cto/context/`.
3. State: "Memory retrieved: YES. Initializing Agent Swarm."
4. If scope, priority, or success criteria are unclear, use `AskUserQuestion` **before** spawning Wave 1.

## ARTIFACT NAMING CONVENTION
Write all wave documents to `@.agents/work/general_[task_id_or_snake_name]/`:
- `wave_01_research.md`
- `wave_02_plan.md`
- `wave_03_implement.md`
- `wave_04_review.md`
- `wave_05_impact.md`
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
