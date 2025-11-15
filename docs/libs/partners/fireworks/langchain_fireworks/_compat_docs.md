# Documentation: _compat.py

## File Metadata

- **Path**: `libs/partners/fireworks/langchain_fireworks/_compat.py`
- **Type**: .py
- **Size**: 964 bytes
- **Lines**: 27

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

## Overview

This is a Python source file: `_compat.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Converts between AIMessage output formats, governed by `output_version`.

## Detailed Analysis

### Functions

#### `_convert_from_v1_to_chat_completions(message: AIMessage)`
- Returns: `AIMessage`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test__compat.py` or `libs_partners_fireworks_langchain_fireworks__compat_test.py`
