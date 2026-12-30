import json
from pathlib import Path
from agent_framework import Agent, InlineSkill, MCPStreamableHTTPTool, SkillFrontmatter, SkillsProvider

# 1. Load the skill definition
skill_definition = json.loads(Path(__file__).with_name("agent-skill.json").read_text())
skill = InlineSkill(
    frontmatter=SkillFrontmatter(
        name=skill_definition["skill_name"].replace("_", "-"),
        description=skill_definition["description"],
    ),
    instructions=skill_definition["execution_logic"] + "\n" + skill_definition["error_handling"]["provisioning_failed"],
)


def create_agent(client, gateway_url="https://gateway.internal.enterprise"):
    # 2. Supply your configured Claude client and enterprise MCP gateway.
    gateway = MCPStreamableHTTPTool(name="mcp_gateway", url=gateway_url)
    # 3. Register the skill when creating the agent.
    return Agent(client=client, name="TelecomServiceAgent", tools=[gateway],
                 context_providers=[SkillsProvider(skill)])


if __name__ == "__main__":
    print("Loaded", skill.frontmatter.name, skill.instructions)
