# Immortal Agent Swarm

This project uses the **Immortal Agent Swarm** — a coordinated system of subagents with a native Kimi CLI skill-based architecture.

## Quick Start

### Launch an Agent

```bash
# Default: Immortal CTO (main orchestrator)
make kimi

# Specific subagents by name
make kimi agent=backend-developer     # Senior Backend Developer
make kimi agent=frontend-developer    # Senior Frontend Developer
make kimi agent=backend-architect     # Senior Backend Architect
make kimi agent=frontend-architect    # Senior Frontend Architect
make kimi agent=qa-automation         # QA Automation Engineer
make kimi agent=qa-architect          # QA Architect
make kimi agent=devops-developer      # Senior DevOps Developer
make kimi agent=devops-architect      # Senior DevOps Architect
make kimi agent=database-architect    # Database Architect
make kimi agent=researcher            # Researcher
make kimi agent=code-quality-architect # Code Quality Architect
make kimi agent=documentation-writer  # Documentation Writer

# Or by partial name match
make kimi agent=backend
make kimi agent=qa

# List all available agents
make list-agents
```

## Documentation

The swarm is configured in `.agents/`:

| Location | Description |
|----------|-------------|
| `.agents/agents/immortal-cto/` | Orchestrator agent definition |
| `.agents/agents/immortal-cto/subagents/` | 12 subagent YAML definitions |
| `.agents/agents/immortal-cto/memory/` | Orchestrator memory files |
| `.agents/agents/immortal-cto/subagents/memory/` | Per-subagent memory files |
| `.agents/agents/immortal-cto/context/` | 6 shared project context YAML files |
| `.agents/skills/` | Native skill modules |
| `AGENTS.md` | This file — project instructions for agents |

## How It Works

1. **The Orchestrator** (Immortal CTO) is the default — it orchestrates tasks and spawns subagents
2. **Technical agents** handle implementation (`backend-developer`, `frontend-developer`, `devops-developer`, `qa-automation`)
3. **Advisory agents** enforce architecture and quality (`backend-architect`, `frontend-architect`, `devops-architect`, `database-architect`, `qa-architect`, `code-quality-architect`)
4. **Utility agents** support the swarm (`researcher`, `documentation-writer`)
5. All agents follow the **memory protocol**: READ at start, UPDATE at end

## Agent Hierarchy

```
Immortal CTO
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

## Memory System

Each agent maintains persistent memory across sessions:
- **Identity & expertise** stored in `.agents/agents/immortal-cto/memory/` (orchestrator) and `.agents/agents/immortal-cto/subagents/memory/` (subagents)
- **Skill assignments** define capabilities
- **Context preservation** for continuous workflows

## Agent Files

| Location | Contents |
|----------|----------|
| `.agents/agents/immortal-cto/agent.yaml` | Kimi CLI orchestrator agent definition |
| `.agents/agents/immortal-cto/subagents/` | Kimi CLI subagent definitions |
| `.agents/agents/immortal-cto/memory/` | Orchestrator memory & identity |
| `.agents/agents/immortal-cto/context/` | Shared project context files |

## Kimi Skill Auto-Triggering

This swarm uses **Kimi CLI native skill discovery**. Skills are automatically detected from `.agents/skills/` based on their `SKILL.md` frontmatter (`name` and `description`).

- **Auto-trigger**: Kimi matches your task description against skill descriptions and injects relevant skills automatically
- **No manual registry**: Skills do not need to be listed in a central index
- **Flow skills supported**: Multi-step skills like `workflow-execution` are fully supported
- **Think tool**: Enabled on all agents for transparent reasoning

When working on tasks, trust that the right skills will be loaded. If you want to explicitly use a skill, mention it by name in your task description.
