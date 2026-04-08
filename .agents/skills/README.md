# Skills Directory

Project-level skills for the Immortal Agent Swarm. These are natively discovered by Kimi CLI from this flat directory structure.

## Directory Structure

```
.agents/skills/
├── SKILL.md.template          # Template for creating new skills
├── README.md                  # This file
│
├── api-design/                # API design principles
├── python-backend/            # Python backend development
├── code-review/               # Standardized code review workflows
├── workflow-execution/        # Agent swarm workflow (type: flow)
└── ... (39 total skills)
```

**Important:** Kimi CLI requires a **flat structure**. Each immediate subdirectory is one skill. Do not nest skills into category folders.

## Available Skills

### By Domain

| Skill | Purpose |
|-------|---------|
| `api-design` | API design principles and standards |
| `graphql-schema` | GraphQL schema design |
| `websocket-realtime` | WebSocket and real-time systems |
| `python-backend` | Python backend development (Django, FastAPI, Flask) |
| `typescript-backend` | TypeScript backend development |
| `typescript-frontend` | Frontend patterns and frameworks |
| `state-management` | Redux, Zustand, state architecture |
| `ui-ux-design` | UI/UX design principles |
| `accessibility-audit` | Accessibility and a11y compliance |
| `microservices-design` | Microservices patterns |
| `system-design` | Distributed systems design |
| `database-migration` | Database migration strategies |
| `migration-planning` | System migration planning |
| `query-optimization` | Database query optimization |
| `ci-cd-pipeline` | CI/CD best practices |
| `infrastructure-terraform` | Infrastructure as Code |
| `security-audit` | Security review and assessment |
| `auth-implementation` | Authentication patterns |
| `performance-profiling` | Performance analysis |
| `caching-strategy` | Caching and optimization |
| `test-strategy` | Test planning and execution |
| `testing-strategy` | Testing methodologies |
| `code-review` | Code review workflows |
| `explore-codebase` | Codebase exploration techniques |
| `git-workflow` | Git best practices |
| `documentation` | Technical writing |
| `documentation-generation` | Automated documentation |
| `prompt-engineering` | Prompt optimization |
| `fact-checking` | Verification and validation |
| `web-search` | Web research techniques |
| `skill-orchestration` | Agent coordination patterns |
| `memory-management` | Context and memory strategies |
| `work-management` | Task and workflow management |
| `workflow-execution` | The 16-step swarm workflow (flow skill) |
| `recall` | Memory retrieval patterns |
| `legacy-modernization` | Legacy system migration |
| `version-migration` | Version upgrade strategies |
| `backend-development` | Backend development patterns |
| `frontend-development` | Frontend development patterns |

## Creating a New Skill

1. Create a directory directly under `.agents/skills/` (e.g., `my-skill/`)
2. Add `SKILL.md` with Kimi-native frontmatter:
   ```yaml
   ---
   name: my-skill
   description: |
     What this skill does. Use when: [trigger conditions].
   metadata:
     swarm_category: utility
   ---
   ```
3. For multi-step workflows, use `type: flow` and include a Mermaid diagram

## Skill Frontmatter Rules

- `name` — Skill identifier (lowercase, hyphens)
- `description` — What it does and when to use it (max 1024 chars)
- `type` — `"standard"` (default) or `"flow"` for Mermaid workflows
- `metadata` — Custom data like `swarm_category` and `swarm_agents`

**Do NOT use:** `version`, `inputs`, `outputs`, `activates_when` at the top level — Kimi discards them.

---

*Total Skills: 39 | All natively discoverable by Kimi CLI*
