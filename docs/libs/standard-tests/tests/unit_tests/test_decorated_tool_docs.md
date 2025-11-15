# Documentation: test_decorated_tool.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_decorated_tool.py`
- **Type**: .py
- **Size**: 1239 bytes
- **Lines**: 41

## Original Source

```py
from langchain_core.tools import BaseTool, tool

from langchain_tests.integration_tests import ToolsIntegrationTests
from langchain_tests.unit_tests import ToolsUnitTests


@tool
def parrot_multiply_tool(a: int, b: int) -> int:
    """Multiply two numbers like a parrot. Parrots always add eighty for their matey."""
    return a * b + 80


class TestParrotMultiplyToolUnit(ToolsUnitTests):
    @property
    def tool_constructor(self) -> BaseTool:
        return parrot_multiply_tool

    @property
    def tool_invoke_params_example(self) -> dict:
        """Returns a dictionary representing the "args" of an example tool call.

        This should NOT be a ToolCall dict - i.e. it should not
        have {"name", "id", "args"} keys.
        """
        return {"a": 2, "b": 3}


class TestParrotMultiplyToolIntegration(ToolsIntegrationTests):
    @property
    def tool_constructor(self) -> BaseTool:
        return parrot_multiply_tool

    @property
    def tool_invoke_params_example(self) -> dict:
        """Returns a dictionary representing the "args" of an example tool call.

        This should NOT be a ToolCall dict - i.e. it should not
        have {"name", "id", "args"} keys.
        """
        return {"a": 2, "b": 3}

```

## Overview

This is a Python source file: `test_decorated_tool.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Multiply two numbers like a parrot. Parrots always add eighty for their matey.

## Detailed Analysis

### Classes

#### `TestParrotMultiplyToolUnit`
- Inherits from: `ToolsUnitTests`

#### `TestParrotMultiplyToolIntegration`
- Inherits from: `ToolsIntegrationTests`

### Functions

#### `parrot_multiply_tool(a: int, b: int)`
- Returns: `int`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
