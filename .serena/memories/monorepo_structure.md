# Monorepo Structure & Architecture Template

## Immortal Agent Swarm (Root)

### Agent System
- **Orchestrator**: `.agents/agents/immortal-cto/agent.yaml`
- **Subagents**: `.agents/agents/immortal-cto/subagents/*.yaml`
- **Memory**: `.agents/agents/immortal-cto/memory/` (orchestrator) + `subagents/memory/` (per-agent)
- **Context**: `.agents/agents/immortal-cto/context/` — shared project context files
- **Skills**: `.agents/skills/` — native Kimi CLI skills with `SKILL.md` frontmatter

### Launch Commands
```bash
make kimi                          # Default orchestrator
make kimi agent=backend-developer  # Direct subagent launch
```

## [Backend Directory] (`[backend-dir]/`)

### Project Structure
```
[backend-dir]/
  # [Describe your backend structure]
  # Example for Django:
  # project_name/       # Main project config
  #   settings/
  #   urls.py
  # apps/               # Application modules
  # requirements/
  # manage.py
```

### Key Dependencies
- [List key frameworks and libraries]

### Database
- [Database type and name]
- [Migration command]

## [Frontend Directory] (`[frontend-dir]/`)

### Project Structure
```
[frontend-dir]/
  # [Describe your frontend structure]
  # Example for Next.js:
  # app/                # Routes and pages
  # components/         # Reusable components
  # hooks/              # Custom React hooks
  # lib/                # Utilities and integrations
  # public/             # Static assets
```

### Key Dependencies
- [List key frameworks and libraries]

### Infrastructure Integration
- [External services used]
