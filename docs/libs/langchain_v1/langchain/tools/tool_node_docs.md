# Documentation: tool_node.py

## File Metadata

- **Path**: `libs/langchain_v1/langchain/tools/tool_node.py`
- **Type**: .py
- **Size**: 477 bytes
- **Lines**: 21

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

## Overview

This is a Python source file: `tool_node.py`

- Imports external modules

### Module Documentation

Utils file included for backwards compat imports.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_tool_node.py` or `libs_langchain_v1_langchain_tools_tool_node_test.py`
