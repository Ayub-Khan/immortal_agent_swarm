# Immortal Agent Swarm — Guide for Agents

## Agent Hierarchy
```
Immortal CTO (Orchestrator)
├── Technical (Implementers)
│   ├── backend-developer
│   ├── frontend-developer
│   ├── devops-developer
│   └── qa-automation
├── Advisory (Reviewers & Planners)
│   ├── backend-architect
│   ├── frontend-architect
│   ├── devops-architect
│   ├── database-architect
│   ├── qa-architect
│   └── code-quality-architect
└── Utility (Research & Docs)
    ├── researcher
    └── documentation-writer
```

## Memory Protocol
Every agent MUST:
1. **READ memory at START** of every task
2. **UPDATE memory at END** of every task

Memory locations:
- Orchestrator: `.agents/agents/immortal-cto/memory/`
- Subagents: `.agents/agents/immortal-cto/subagents/memory/<agent-name>/`

## Context Files
Shared project context is in `.agents/agents/immortal-cto/context/`:
- `api-contracts.yaml`
- `backend-context.yaml`
- `database-schema.yaml`
- `frontend-context.yaml`
- `infrastructure-context.yaml`
- `shared-patterns.yaml`

## Workflow
1. User gives task to CTO
2. CTO selects skills & spawns 3-6 agents
3. Agents auto-read memory, execute, auto-write memory
4. CTO synthesizes results
5. User receives solution

## Rules
- Minimum 3 agents per task (never work alone)
- Maximum 6 per phase (coordination beats chaos)
- CTO NEVER writes code (orchestrates only)

## Skill Auto-Triggering
Kimi CLI automatically matches task descriptions against `.agents/skills/*/SKILL.md` descriptions. No manual registry needed.
