
import json

from my_harness.tools.registry import ToolRegistry


class ToolDispatcher:
    def __init__(self, registry: ToolRegistry):
        self.registry = registry

    def dispatch(self, name: str, raw_arguments: str):
        tool = self.registry.get(name)

        try:
            arguments = json.loads(raw_arguments)
        except json.JSONDecodeError as exc:
            raise ValueError("Invalid JSON tool arguments.") from exc

        if not isinstance(arguments, dict):
            raise ValueError("Tool arguments must be a JSON object.")

        schema = tool.parameters
        properties = schema.get("properties", {})
        required = schema.get("required", [])

        missing = set(required) - arguments.keys()
        unexpected = arguments.keys() - properties.keys()

        if missing:
            raise ValueError(f"Missing arguments: {sorted(missing)}")

        if unexpected:
            raise ValueError(f"Unexpected arguments: {sorted(unexpected)}")

        # Basic runtime type validation.
        for key, value in arguments.items():
            expected_type = properties[key]["type"]

            if expected_type == "string" and not isinstance(value, str):
                raise ValueError(f"{key} must be a string.")

            if expected_type == "integer":
                if type(value) is not int:
                    raise ValueError(f"{key} must be an integer.")

            if expected_type == "number":
                if type(value) not in (int, float):
                    raise ValueError(f"{key} must be a number.")

            if expected_type == "boolean" and type(value) is not bool:
                raise ValueError(f"{key} must be a boolean.")

        return tool.handler(**arguments)
