# File Documentation: libs/langchain_v1/langchain/tools/tool_node.py

## File Metadata

- **Path**: `libs/langchain_v1/langchain/tools/tool_node.py`
- **Filename**: `tool_node.py`
- **Extension**: `.py`
- **Size**: 477 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/langchain/tools/tool_node.py`.

## Original Source

```py
"""Utils file included for backwards compat imports."""

from langgraph.prebuilt import InjectedState, InjectedStore, ToolRuntime
from langgraph.prebuilt.tool_node import (
    ToolCallRequest,
    ToolCallWithContext,
    ToolCallWrapper,
)
from langgraph.prebuilt.tool_node import (
    ToolNode as _ToolNode,  # noqa: F401
)

__all__ = [
    "InjectedState",
    "InjectedStore",
    "ToolCallRequest",
    "ToolCallWithContext",
    "ToolCallWrapper",
    "ToolRuntime",
]

```

## High-Level Overview

**File**: `libs/langchain_v1/langchain/tools/tool_node.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langgraph.prebuilt import InjectedState, InjectedStore, ToolRuntime`
- `langgraph.prebuilt.tool_node import (`
- `langgraph.prebuilt.tool_node import (`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain_v1/langchain/tools/tool_node.py](../../../../libs/langchain_v1/langchain/tools/tool_node.py)
- **Keyword Index**: [tool_node.py_kw.md](./tool_node.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

