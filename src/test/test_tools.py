import json

import pytest

from my_harness.tools.builtins import create_default_registry
from my_harness.tools.dispatcher import ToolDispatcher


@pytest.fixture
def dispatcher():
    registry = create_default_registry()
    return ToolDispatcher(registry)


def test_registry_contains_calculator():
    registry = create_default_registry()

    tool = registry.get("calculator")

    assert tool.name == "calculator"


def test_registry_generates_openai_schema():
    registry = create_default_registry()

    schemas = registry.get_schemas()

    assert len(schemas) == 1
    assert schemas[0]["name"] == "calculator"
    assert schemas[0]["strict"] is True


def test_dispatch_calculator(dispatcher):
    result = dispatcher.dispatch(
        "calculator",
        json.dumps({"expression": "10 + 20 * 3"}),
    )

    assert result == 70


def test_dispatch_rejects_unknown_tool(dispatcher):
    with pytest.raises(ValueError, match="Unknown tool"):
        dispatcher.dispatch("unknown_tool", "{}")


def test_dispatch_rejects_missing_arguments(dispatcher):
    with pytest.raises(ValueError, match="Missing arguments"):
        dispatcher.dispatch("calculator", "{}")


def test_dispatch_rejects_unexpected_arguments(dispatcher):
    arguments = {
        "expression": "10 + 20",
        "command": "rm -rf /",
    }

    with pytest.raises(ValueError, match="Unexpected arguments"):
        dispatcher.dispatch("calculator", json.dumps(arguments))


def test_dispatch_rejects_invalid_json(dispatcher):
    with pytest.raises(ValueError, match="Invalid JSON"):
        dispatcher.dispatch("calculator", "{invalid}")
