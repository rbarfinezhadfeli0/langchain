# Documentation: utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/utils.py`
- **Type**: .py
- **Size**: 556 bytes
- **Lines**: 20

## Original Source

```py
from collections.abc import Sequence

from langchain_core.tools import BaseTool


def validate_tools_single_input(class_name: str, tools: Sequence[BaseTool]) -> None:
    """Validate tools for single input.

    Args:
        class_name: Name of the class.
        tools: List of tools to validate.

    Raises:
        ValueError: If a multi-input tool is found in tools.
    """
    for tool in tools:
        if not tool.is_single_input:
            msg = f"{class_name} does not support multi-input tool {tool.name}."
            raise ValueError(msg)

```

## Overview

This is a Python source file: `utils.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Validate tools for single input.

    Args:
        class_name: Name of the class.
        tools: List of tools to validate.

    Raises:
        ValueError: If a multi-input tool is found in tools.

## Detailed Analysis

### Functions

#### `validate_tools_single_input(class_name: str, tools: Sequence[BaseTool])`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_utils.py` or `libs_langchain_langchain_classic_agents_utils_test.py`
