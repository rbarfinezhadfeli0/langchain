# Documentation: libs/standard-tests/tests/unit_tests/test_basic_tool.py

## File Metadata
- **Path**: `libs/standard-tests/tests/unit_tests/test_basic_tool.py`
- **Type**: .py
- **Size**: 3229 bytes (3.15 KB)
- **Lines**: 97
- **Last Modified**: 1763196665.0

---

## Original Source

```py
from typing import Literal

from langchain_core.tools import BaseTool
from typing_extensions import override

from langchain_tests.integration_tests import ToolsIntegrationTests
from langchain_tests.unit_tests import ToolsUnitTests


class ParrotMultiplyTool(BaseTool):
    name: str = "ParrotMultiplyTool"
    description: str = (
        "Multiply two numbers like a parrot. Parrots always add eighty for their matey."
    )

    @override
    def _run(self, a: int, b: int) -> int:
        return a * b + 80


class ParrotMultiplyArtifactTool(BaseTool):
    name: str = "ParrotMultiplyArtifactTool"
    description: str = (
        "Multiply two numbers like a parrot. Parrots always add eighty for their matey."
    )
    response_format: Literal["content_and_artifact"] = "content_and_artifact"

    @override
    def _run(self, a: int, b: int) -> tuple[int, str]:
        return a * b + 80, "parrot artifact"


class TestParrotMultiplyToolUnit(ToolsUnitTests):
    @property
    def tool_constructor(self) -> type[ParrotMultiplyTool]:
        return ParrotMultiplyTool

    @property
    def tool_constructor_params(self) -> dict:
        # if your tool constructor instead required initialization arguments like
        # `def __init__(self, some_arg: int):`, you would return those here
        # as a dictionary, e.g.: `return {'some_arg': 42}`
        return {}

    @property
    def tool_invoke_params_example(self) -> dict:
        """Returns a dictionary representing the "args" of an example tool call.

        This should NOT be a ToolCall dict - i.e. it should not
        have {"name", "id", "args"} keys.
        """
        return {"a": 2, "b": 3}


class TestParrotMultiplyToolIntegration(ToolsIntegrationTests):
    @property
    def tool_constructor(self) -> type[ParrotMultiplyTool]:
        return ParrotMultiplyTool

    @property
    def tool_constructor_params(self) -> dict:
        # if your tool constructor instead required initialization arguments like
        # `def __init__(self, some_arg: int):`, you would return those here
        # as a dictionary, e.g.: `return {'some_arg': 42}`
        return {}

    @property
    def tool_invoke_params_example(self) -> dict:
        """Returns a dictionary representing the "args" of an example tool call.

        This should NOT be a ToolCall dict - i.e. it should not
        have {"name", "id", "args"} keys.
        """
        return {"a": 2, "b": 3}


class TestParrotMultiplyArtifactToolIntegration(ToolsIntegrationTests):
    @property
    def tool_constructor(self) -> type[ParrotMultiplyArtifactTool]:
        return ParrotMultiplyArtifactTool

    @property
    def tool_constructor_params(self) -> dict:
        # if your tool constructor instead required initialization arguments like
        # `def __init__(self, some_arg: int):`, you would return those here
        # as a dictionary, e.g.: `return {'some_arg': 42}`
        return {}

    @property
    def tool_invoke_params_example(self) -> dict:
        """Returns a dictionary representing the "args" of an example tool call.

        This should NOT be a ToolCall dict - i.e. it should not
        have {"name", "id", "args"} keys.
        """
        return {"a": 2, "b": 3}

```

---

## High-Level Overview

**Module Description:**
Returns a dictionary representing the "args" of an example tool call.

        This should NOT be a ToolCall dict - i.e. it should not
        have {"name", "id", "args"} keys.
        

**Summary:**
- **Imports**: 5 modules/functions imported
- **Classes**: 5 class definitions
- **Functions**: 11 function definitions

---

## Detailed Walkthrough

### Classes

#### `ParrotMultiplyTool` (line 10)

**Methods**: `_run`

#### `ParrotMultiplyArtifactTool` (line 21)

**Methods**: `_run`

#### `TestParrotMultiplyToolUnit` (line 33)

**Methods**: `tool_constructor`, `tool_constructor_params`, `tool_invoke_params_example`

#### `TestParrotMultiplyToolIntegration` (line 55)

**Methods**: `tool_constructor`, `tool_constructor_params`, `tool_invoke_params_example`

#### `TestParrotMultiplyArtifactToolIntegration` (line 77)

**Methods**: `tool_constructor`, `tool_constructor_params`, `tool_invoke_params_example`

### Functions

#### `_run(self, a, b)` (line 17)

#### `_run(self, a, b)` (line 29)

#### `tool_constructor(self)` (line 35)

#### `tool_constructor_params(self)` (line 39)

#### `tool_invoke_params_example(self)` (line 46)

Returns a dictionary representing the "args" of an example tool call.

This should NOT be a ToolCall dict - i.e. it should not
have {"name", "id", "args"} keys.

#### `tool_constructor(self)` (line 57)

#### `tool_constructor_params(self)` (line 61)

#### `tool_invoke_params_example(self)` (line 68)

Returns a dictionary representing the "args" of an example tool call.

This should NOT be a ToolCall dict - i.e. it should not
have {"name", "id", "args"} keys.

#### `tool_constructor(self)` (line 79)

#### `tool_constructor_params(self)` (line 83)

#### `tool_invoke_params_example(self)` (line 90)

Returns a dictionary representing the "args" of an example tool call.

This should NOT be a ToolCall dict - i.e. it should not
have {"name", "id", "args"} keys.

### Dependencies

**Imported modules:**
- `langchain_core.tools.BaseTool`
- `langchain_tests.integration_tests.ToolsIntegrationTests`
- `langchain_tests.unit_tests.ToolsUnitTests`
- `typing.Literal`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/standard-tests/tests/unit_tests/test_basic_tool.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
