import json
import os
from typing import Optional


class Agent:
    def __init__(self, name: str, description: str, tools: list):
        self.name = name
        self.description = description
        self.tools = tools

    def can_handle(self, command_tools: list) -> bool:
        for tool in command_tools:
            if tool in self.tools:
                return True
        return False


class Orchestrator:
    def __init__(self, blueprint_dir: str = "blueprints"):
        self.agents: list[Agent] = []
        self._load_agents(blueprint_dir)

    def _load_agents(self, directory: str):
        if not os.path.exists(directory):
            os.makedirs(directory)
            return

        for filename in os.listdir(directory):
            if not filename.endswith(".json"):
                continue

            try:
                with open(os.path.join(directory, filename), 'r') as f:
                    data = json.load(f)
                    self.agents.append(
                        Agent(
                            name=data["name"],
                            description=data.get("description", ""),
                            tools=data.get("tools", [])
                        )
                    )
            except Exception as exception:
                print(f"Failed to load blueprint {filename}: {exception}")

    def get_agent_for_command(self, tools_in_command: list) -> Optional[Agent]:
        if not tools_in_command:
            return self.agents[0] if self.agents else None

        for agent in self.agents:
            if agent.can_handle(tools_in_command):
                return agent
        return None
