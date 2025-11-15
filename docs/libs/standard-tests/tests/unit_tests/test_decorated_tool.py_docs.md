# File Documentation: libs/standard-tests/tests/unit_tests/test_decorated_tool.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_decorated_tool.py`
- **Filename**: `test_decorated_tool.py`
- **Extension**: `.py`
- **Size**: 1,239 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/tests/unit_tests/test_decorated_tool.py`.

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

## High-Level Overview

**File**: `libs/standard-tests/tests/unit_tests/test_decorated_tool.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.tools import BaseTool, tool`
- `langchain_tests.integration_tests import ToolsIntegrationTests`
- `langchain_tests.unit_tests import ToolsUnitTests`

#### Classes

This file defines the following classes:

- `TestParrotMultiplyToolUnit`
- `TestParrotMultiplyToolIntegration`

#### Functions

This file defines the following functions:

- `parrot_multiply_tool(a: int, b: int)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/tests/unit_tests/test_decorated_tool.py](../../../../libs/standard-tests/tests/unit_tests/test_decorated_tool.py)
- **Keyword Index**: [test_decorated_tool.py_kw.md](./test_decorated_tool.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

