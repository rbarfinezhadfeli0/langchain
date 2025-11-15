# File Documentation: libs/partners/fireworks/langchain_fireworks/_compat.py

## File Metadata

- **Path**: `libs/partners/fireworks/langchain_fireworks/_compat.py`
- **Filename**: `_compat.py`
- **Extension**: `.py`
- **Size**: 964 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/fireworks/langchain_fireworks/_compat.py`.

## Original Source

```py
"""Converts between AIMessage output formats, governed by `output_version`."""

from __future__ import annotations

from langchain_core.messages import AIMessage


def _convert_from_v1_to_chat_completions(message: AIMessage) -> AIMessage:
    """Convert a v1 message to the Chat Completions format."""
    if isinstance(message.content, list):
        new_content: list = []
        for block in message.content:
            if isinstance(block, dict):
                block_type = block.get("type")
                if block_type == "text":
                    # Strip annotations
                    new_content.append({"type": "text", "text": block["text"]})
                elif block_type in ("reasoning", "tool_call"):
                    pass
                else:
                    new_content.append(block)
            else:
                new_content.append(block)
        return message.model_copy(update={"content": new_content})

    return message

```

## High-Level Overview

**File**: `libs/partners/fireworks/langchain_fireworks/_compat.py`

This file contains 27 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `langchain_core.messages import AIMessage`

#### Functions

This file defines the following functions:

- `_convert_from_v1_to_chat_completions(message: AIMessage)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/fireworks/langchain_fireworks/_compat.py](../../../../libs/partners/fireworks/langchain_fireworks/_compat.py)
- **Keyword Index**: [_compat.py_kw.md](./_compat.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

