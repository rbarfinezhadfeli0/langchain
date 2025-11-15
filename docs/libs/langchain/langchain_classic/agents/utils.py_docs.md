# File Documentation: libs/langchain/langchain_classic/agents/utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/utils.py`
- **Filename**: `utils.py`
- **Extension**: `.py`
- **Size**: 556 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/utils.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/utils.py`

This file contains 20 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Sequence`
- `langchain_core.tools import BaseTool`

#### Functions

This file defines the following functions:

- `validate_tools_single_input(class_name: str, tools: Sequence[BaseTool])`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/utils.py](../../../../libs/langchain/langchain_classic/agents/utils.py)
- **Keyword Index**: [utils.py_kw.md](./utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

