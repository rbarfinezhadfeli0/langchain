# File Documentation: libs/cli/langchain_cli/integration_template/tests/integration_tests/test_tools.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_tools.py`
- **Filename**: `test_tools.py`
- **Extension**: `.py`
- **Size**: 925 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_tools.py`.

## Original Source

```py
from typing import Type

from __module_name__.tools import __ModuleName__Tool
from langchain_tests.integration_tests import ToolsIntegrationTests


class TestParrotMultiplyToolIntegration(ToolsIntegrationTests):
    @property
    def tool_constructor(self) -> Type[__ModuleName__Tool]:
        return __ModuleName__Tool

    @property
    def tool_constructor_params(self) -> dict:
        # if your tool constructor instead required initialization arguments like
        # `def __init__(self, some_arg: int):`, you would return those here
        # as a dictionary, e.g.: `return {'some_arg': 42}`
        return {}

    @property
    def tool_invoke_params_example(self) -> dict:
        """
        Returns a dictionary representing the "args" of an example tool call.

        This should NOT be a ToolCall dict - i.e. it should not have
        `{"name", "id", "args"}` keys.
        """
        return {"a": 2, "b": 3}

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_tools.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Type`
- `__module_name__.tools import __ModuleName__Tool`
- `langchain_tests.integration_tests import ToolsIntegrationTests`

#### Classes

This file defines the following classes:

- `TestParrotMultiplyToolIntegration`

## Related Files

- **Source**: [libs/cli/langchain_cli/integration_template/tests/integration_tests/test_tools.py](../../../../../../libs/cli/langchain_cli/integration_template/tests/integration_tests/test_tools.py)
- **Keyword Index**: [test_tools.py_kw.md](./test_tools.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

