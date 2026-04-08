#!/usr/bin/env python3
"""
Patch Kimi CLI to pass MCP server configs to subagents.
This enables Serena (and any other MCP servers) for the entire agent swarm.

Run this script after every Kimi CLI update to re-apply the patch.
"""

import json
import sys
from pathlib import Path

BUILDER_PATH = Path.home() / ".local/share/uv/tools/kimi-cli/lib/python3.13/site-packages/kimi_cli/subagents/builder.py"
PYC_PATH = BUILDER_PATH.parent / "__pycache__" / "builder.cpython-313.pyc"

PATCHED_SOURCE = '''from __future__ import annotations

import json
from pathlib import Path

from kimi_cli.llm import clone_llm_with_model_alias
from kimi_cli.soul.agent import Agent, Runtime, load_agent
from kimi_cli.subagents.models import AgentLaunchSpec, AgentTypeDefinition


def _get_global_mcp_configs() -> list[dict]:
    """Read global MCP configs from ~/.kimi/mcp.json for subagent inheritance."""
    mcp_json = Path.home() / ".kimi" / "mcp.json"
    if not mcp_json.exists():
        return []
    try:
        data = json.loads(mcp_json.read_text(encoding="utf-8"))
        return [data]
    except (json.JSONDecodeError, OSError):
        return []


class SubagentBuilder:
    def __init__(self, root_runtime: Runtime):
        self._root_runtime = root_runtime

    async def build_builtin_instance(
        self,
        *,
        agent_id: str,
        type_def: AgentTypeDefinition,
        launch_spec: AgentLaunchSpec,
    ) -> Agent:
        effective_model = self.resolve_effective_model(type_def=type_def, launch_spec=launch_spec)
        llm_override = clone_llm_with_model_alias(
            self._root_runtime.llm,
            self._root_runtime.config,
            effective_model,
            session_id=self._root_runtime.session.id,
            oauth=self._root_runtime.oauth,
        )
        runtime = self._root_runtime.copy_for_subagent(
            agent_id=agent_id,
            subagent_type=type_def.name,
            llm_override=llm_override,
        )
        # INJECTED: Pass global MCP configs so subagents can use Serena and other MCP servers
        mcp_configs = _get_global_mcp_configs()
        return await load_agent(
            type_def.agent_file,
            runtime,
            mcp_configs=mcp_configs,
        )

    @staticmethod
    def resolve_effective_model(
        *, type_def: AgentTypeDefinition, launch_spec: AgentLaunchSpec
    ) -> str | None:
        return launch_spec.model_override or launch_spec.effective_model or type_def.default_model
'''


def main():
    if not BUILDER_PATH.exists():
        print(f"ERROR: Kimi CLI builder.py not found at {BUILDER_PATH}")
        print("Is Kimi CLI installed? Try: uv tool install kimi-cli")
        sys.exit(1)

    current = BUILDER_PATH.read_text()
    if "INJECTED: Pass global MCP configs" in current:
        print("Patch already applied. Checking .pyc cache...")
    else:
        BUILDER_PATH.write_text(PATCHED_SOURCE)
        print(f"Patched {BUILDER_PATH}")

    # Always clear the .pyc cache so the patch takes effect on next launch
    if PYC_PATH.exists():
        PYC_PATH.unlink()
        print(f"Cleared {PYC_PATH}")

    print("\\n✅ Patch applied. Restart Kimi CLI for changes to take effect.")
    print("   (Exit this session and start a new one)")


if __name__ == "__main__":
    main()
