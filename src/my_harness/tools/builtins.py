
from my_harness.tools.calculator import calculate
from my_harness.tools.registry import Tool, ToolRegistry


def create_default_registry() -> ToolRegistry:
    registry = ToolRegistry()

    calculator = Tool(
        name="calculator",
        description=(
            "Evaluate a mathematical expression. "
            "Supports addition, subtraction, multiplication, "
            "division, exponentiation, and parentheses."
        ),
        parameters={
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "The mathematical expression to evaluate.",
                }
            },
            "required": ["expression"],
            "additionalProperties": False,
        },
        handler=calculate,
    )

    registry.register(calculator)

    return registry
