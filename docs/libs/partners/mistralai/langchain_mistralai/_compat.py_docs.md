# File Documentation: libs/partners/mistralai/langchain_mistralai/_compat.py

## File Metadata

- **Path**: `libs/partners/mistralai/langchain_mistralai/_compat.py`
- **Filename**: `_compat.py`
- **Extension**: `.py`
- **Size**: 4,386 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/mistralai/langchain_mistralai/_compat.py`.

## Original Source

```py
"""Derivations of standard content blocks from mistral content."""

from __future__ import annotations

from langchain_core.messages import AIMessage, AIMessageChunk
from langchain_core.messages import content as types
from langchain_core.messages.block_translators import register_translator


def _convert_from_v1_to_mistral(
    content: list[types.ContentBlock],
    model_provider: str | None,
) -> str | list[str | dict]:
    new_content: list = []
    for block in content:
        if block["type"] == "text":
            new_content.append({"text": block.get("text", ""), "type": "text"})

        elif (
            block["type"] == "reasoning"
            and (reasoning := block.get("reasoning"))
            and isinstance(reasoning, str)
            and model_provider == "mistralai"
        ):
            new_content.append(
                {
                    "type": "thinking",
                    "thinking": [{"type": "text", "text": reasoning}],
                }
            )

        elif (
            block["type"] == "non_standard"
            and "value" in block
            and model_provider == "mistralai"
        ):
            new_content.append(block["value"])
        elif block["type"] == "tool_call":
            continue
        else:
            new_content.append(block)

    return new_content


def _convert_to_v1_from_mistral(message: AIMessage) -> list[types.ContentBlock]:
    """Convert mistral message content to v1 format."""
    if isinstance(message.content, str):
        content_blocks: list[types.ContentBlock] = [
            {"type": "text", "text": message.content}
        ]

    else:
        content_blocks = []
        for block in message.content:
            if isinstance(block, str):
                content_blocks.append({"type": "text", "text": block})

            elif isinstance(block, dict):
                if block.get("type") == "text" and isinstance(block.get("text"), str):
                    text_block: types.TextContentBlock = {
                        "type": "text",
                        "text": block["text"],
                    }
                    if "index" in block:
                        text_block["index"] = block["index"]
                    content_blocks.append(text_block)

                elif block.get("type") == "thinking" and isinstance(
                    block.get("thinking"), list
                ):
                    for sub_block in block["thinking"]:
                        if (
                            isinstance(sub_block, dict)
                            and sub_block.get("type") == "text"
                        ):
                            reasoning_block: types.ReasoningContentBlock = {
                                "type": "reasoning",
                                "reasoning": sub_block.get("text", ""),
                            }
                            if "index" in block:
                                reasoning_block["index"] = block["index"]
                            content_blocks.append(reasoning_block)

                else:
                    non_standard_block: types.NonStandardContentBlock = {
                        "type": "non_standard",
                        "value": block,
                    }
                    content_blocks.append(non_standard_block)
            else:
                continue

    if (
        len(content_blocks) == 1
        and content_blocks[0].get("type") == "text"
        and content_blocks[0].get("text") == ""
        and message.tool_calls
    ):
        content_blocks = []

    for tool_call in message.tool_calls:
        content_blocks.append(
            {
                "type": "tool_call",
                "name": tool_call["name"],
                "args": tool_call["args"],
                "id": tool_call.get("id"),
            }
        )

    return content_blocks


def translate_content(message: AIMessage) -> list[types.ContentBlock]:
    """Derive standard content blocks from a message with mistral content."""
    return _convert_to_v1_from_mistral(message)


def translate_content_chunk(message: AIMessageChunk) -> list[types.ContentBlock]:
    """Derive standard content blocks from a message chunk with mistral content."""
    return _convert_to_v1_from_mistral(message)


register_translator("mistralai", translate_content, translate_content_chunk)

```

## High-Level Overview

**File**: `libs/partners/mistralai/langchain_mistralai/_compat.py`

This file contains 126 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `langchain_core.messages import AIMessage, AIMessageChunk`
- `langchain_core.messages import content as types`
- `langchain_core.messages.block_translators import register_translator`

#### Functions

This file defines the following functions:

- `_convert_from_v1_to_mistral(
    content: list[types.ContentBlock],
    model_provider: str | None,
)`
- `_convert_to_v1_from_mistral(message: AIMessage)`
- `translate_content(message: AIMessage)`
- `translate_content_chunk(message: AIMessageChunk)`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/mistralai/langchain_mistralai/_compat.py](../../../../libs/partners/mistralai/langchain_mistralai/_compat.py)
- **Keyword Index**: [_compat.py_kw.md](./_compat.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

