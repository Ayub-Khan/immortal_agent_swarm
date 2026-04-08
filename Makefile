# Immortal Agent Swarm - Kimi Launcher
# Usage:
#   make kimi              # Launch with default agent (00-immortal-cto)
#   make kimi agent=backend # Launch by partial name match
#   make list-agents       # List all available agents

# Default agent file
DEFAULT_AGENT := .agents/agents/immortal-cto/agent.yaml
AGENTS_DIR := .agents/agents

# Get agent file based on agent name/path
# If agent=NAME, find agent.yaml under matching subdirectory or subagent yaml
ifdef agent
    # Try to find top-level agent directory first
    AGENT_DIR := $(shell find $(AGENTS_DIR) -type d -name "*$(agent)*" | head -1)
    ifneq ($(AGENT_DIR),)
        AGENT_FILE := $(AGENT_DIR)/agent.yaml
    else
        # Try to find subagent yaml file
        AGENT_FILE := $(shell find $(AGENTS_DIR) -name "*$(agent)*.yaml" | head -1)
    endif
else
    AGENT_FILE := $(DEFAULT_AGENT)
endif

# Verify agent file exists
ifeq ($(wildcard $(AGENT_FILE)),)
    $(error Agent file not found: $(AGENT_FILE))
endif

.PHONY: kimi list-agents help

# Default target
kimi: ## Launch kimi with selected agent (use agent=NUM or agent=NAME to select)
	@echo "🚀 Launching kimi with agent: $(AGENT_FILE)"
	@kimi --agent-file $(AGENT_FILE)

kimi-web: ## Launch kimi web with selected agent (use agent=NUM or agent=NAME to select)
	@echo "🚀 Launching kimi web with agent: $(AGENT_FILE)"
	@kimi web --agent-file $(AGENT_FILE)

list-agents: ## List all available agents
	@echo "📋 Available Agents:"
	@echo "===================="
	@find $(AGENTS_DIR) -name "agent.yaml" -exec dirname {} \; | sed 's|$(AGENTS_DIR)/||' | nl
	@echo ""
	@echo "Usage: make kimi agent=NAME"
	@echo "Examples:"
	@echo "  make kimi                          # Default (immortal-cto)"
	@echo "  make kimi agent=backend-developer  # Launch backend developer subagent directly"
	@echo "  make kimi agent=security           # Partial name match"

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'
