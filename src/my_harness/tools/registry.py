from csv import list_dialects
from dataclasses import dataclass
from typing import Any, Callable



@dataclass
class Tool:
    name: str
    description: str
    parameters: dict[str, Any]
    handler: Callable[..., Any]

    def to_openai_schema(self) -> dict:
        """convert our internal tool into openai function scheme"""

        return {
            "type": "function",
            "name": self.name,
            "description": self.description,
            "parameter": self.parameters,
            "strict": True, ## right now i dont know what the fuck is strict
        }


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Tool] = {}

    def register(self, tool:Tool) -> None:
        if tool.name in self._tools:
            raise ValueError(f"Tool already registered: {tool.name}")

        self._tools[tool.name] = tool


    def get(self, name: str) -> Tool:
        if name not in self._tools:
            raise ValueError(f'Unknown tool: {name}')

        return self._tools[name]


    def get_schemas(self) -> list[dict]:
        return [
                tool.to_openai_schema()
                for tool in self._tools.values()
        ]
