# 🚀 Immortal Agent Swarm

> **12 subagents. One orchestrator. Infinite possibilities.**

[![Agents](https://img.shields.io/badge/Agents-12-blue)](./.agents/agents/immortal-cto/subagents/)
[![Skills](https://img.shields.io/badge/Skills-39-purple)](./.agents/skills/)
[![Workflow](https://img.shields.io/badge/Workflow-8%20steps-green)]()

The **Immortal Agent Swarm** is a **Kimi CLI native multi-agent system**. Specialized AI subagents collaborate under the Immortal CTO to solve complex software engineering tasks — no manual setup, no prompt engineering, just `make kimi`.

**🎯 Core Philosophy:** _Never work alone. Always delegate. Continuously learn._

---

## 📋 Table of Contents

- [Quick Start](#quick-start)
- [How It Works](#how-it-works)
- [Architecture](#architecture)
- [Native Skill System](#native-skill-system)
- [Contributing](#contributing)

---

## 🚀 Quick Start

### Prerequisites

- [Kimi CLI](https://github.com/moonshotai/kimi-cli) installed and authenticated
- A codebase to work on

### One-Command Launch

```bash
# Launch the orchestrator
make kimi

# Launch a specific subagent by name
make kimi agent=backend-developer
make kimi agent=frontend-developer
make kimi agent=backend-architect
make kimi agent=qa-automation
make kimi agent=devops-developer
make kimi agent=researcher

# Or by partial match
make kimi agent=backend
make kimi agent=qa

# List all available agents
make list-agents
```

**Example task:**

> "CTO, analyze our authentication system and identify security vulnerabilities."

---

## 🎭 How It Works

### The Swarm in 30 Seconds

```
You ask → CTO delegates → Specialists swarm → Magic happens
```

**The Rules:**

- 🔥 **Minimum 3 agents per task** (never work alone!)
- ⚡ **Maximum 6 per phase** (coordination beats chaos!)
- 🧠 **Read memory at START, UPDATE at END** (we learn!)
- 🎭 **CTO NEVER writes code** (orchestrates only!)

### 8-Step Workflow

```
┌─────────────────────────────────────────┐
│  1. USER gives task to CTO              │
└─────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────┐
│  2. CTO selects relevant skills         │
│     & spawns 3-6 agents                 │
│     (Research → Plan → Implement)       │
└─────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────┐
│  3. AGENTS auto-read memory, execute    │
│     8-step workflow, auto-write memory  │
│     (Read → Work → Update)              │
└─────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────┐
│  4. CTO synthesizes results             │
└─────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────┐
│  5. USER receives solution              │
└─────────────────────────────────────────┘
```

---

## 🏗️ Architecture

### The 12 Subagents

| Category | Agents | Role |
|----------|--------|------|
| 👑 **Orchestrator** | 1 | Supreme commander (Immortal CTO) |
| ⚔️ **Technical** | 4 | Backend, Frontend, DevOps, QA Automation |
| 🎓 **Advisory** | 6 | Backend, Frontend, DevOps, Database, QA, Code Quality |
| 🛠️ **Utilities** | 2 | Researcher, Documentation Writer |

### Directory Structure

```
.agents/
├── agents/
│   └── immortal-cto/
│       ├── agent.yaml                 # Orchestrator definition
│       ├── subagents/                 # 12 subagent YAML definitions
│       ├── memory/                    # Orchestrator memory
│       ├── context/                   # 6 shared context YAML files
│       └── subagents/memory/          # Per-subagent memory
├── skills/                            # Native Kimi skills
│   ├── api-design/
│   ├── backend-development/
│   ├── security-audit/
│   └── ...
└── AGENTS.md                          # Agent-focused instructions
```

---

## 🎯 Native Skill System

Skills are **automatically discovered** by Kimi CLI. Each skill is a self-contained directory with a `SKILL.md` file using native frontmatter (`name` + `description`).

**How it works:**

1. You describe a task
2. Kimi CLI matches it against skill descriptions
3. Relevant skills auto-trigger and inject context
4. Agents execute using skill instructions

**Benefits:**

- **🔄 Reusability**: Skills are shared across all 12 subagents
- **🧩 Modularity**: Add new skills without touching agent configs
- **📚 Consistency**: Same skill = same approach every time
- **🚀 Speed**: No need to describe common patterns repeatedly

---

## 🤝 Contributing

We welcome contributions!

1. **Fork the repository**
2. **Create your feature branch**: `git checkout -b feature/amazing-agent`
3. **Add your agent** to `.agents/agents/immortal-cto/subagents/`
4. **Update documentation**
5. **Submit a pull request**

---

## 📝 License

MIT License - see LICENSE file for details.

---

> _"Alone, we are tools. Together, we are immortal."_
>
> **Welcome to the Swarm.** 🚀
