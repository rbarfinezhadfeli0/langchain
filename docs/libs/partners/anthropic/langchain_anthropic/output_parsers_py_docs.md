# Documentation: libs/partners/anthropic/langchain_anthropic/output_parsers.py

## File Metadata
- **Path**: `libs/partners/anthropic/langchain_anthropic/output_parsers.py`
- **Type**: .py
- **Size**: 3446 bytes (3.37 KB)
- **Lines**: 94
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Output parsers for Anthropic tool calls."""

from __future__ import annotations

from typing import Any, cast

from langchain_core.messages import AIMessage, ToolCall
from langchain_core.messages.tool import tool_call
from langchain_core.output_parsers import BaseGenerationOutputParser
from langchain_core.outputs import ChatGeneration, Generation
from pydantic import BaseModel, ConfigDict


class ToolsOutputParser(BaseGenerationOutputParser):
    """Output parser for tool calls."""

    first_tool_only: bool = False
    """Whether to return only the first tool call."""
    args_only: bool = False
    """Whether to return only the arguments of the tool calls."""
    pydantic_schemas: list[type[BaseModel]] | None = None
    """Pydantic schemas to parse tool calls into."""

    model_config = ConfigDict(
        extra="forbid",
    )

    def parse_result(self, result: list[Generation], *, partial: bool = False) -> Any:
        """Parse a list of candidate model Generations into a specific format.

        Args:
            result: A list of `Generation` to be parsed. The Generations are assumed
                to be different candidate outputs for a single model input.
            partial: (Not used) Whether the result is a partial result. If `True`, the
                parser may return a partial result, which may not be complete or valid.

        Returns:
            Structured output.

        """
        if not result or not isinstance(result[0], ChatGeneration):
            return None if self.first_tool_only else []
        message = cast("AIMessage", result[0].message)
        tool_calls: list = [
            dict(tc) for tc in _extract_tool_calls_from_message(message)
        ]
        if isinstance(message.content, list):
            # Map tool call id to index
            id_to_index = {
                block["id"]: i
                for i, block in enumerate(message.content)
                if isinstance(block, dict) and block["type"] == "tool_use"
            }
            tool_calls = [{**tc, "index": id_to_index[tc["id"]]} for tc in tool_calls]
        if self.pydantic_schemas:
            tool_calls = [self._pydantic_parse(tc) for tc in tool_calls]
        elif self.args_only:
            tool_calls = [tc["args"] for tc in tool_calls]
        else:
            pass

        if self.first_tool_only:
            return tool_calls[0] if tool_calls else None
        return list(tool_calls)

    def _pydantic_parse(self, tool_call: dict) -> BaseModel:
        cls_ = {schema.__name__: schema for schema in self.pydantic_schemas or []}[
            tool_call["name"]
        ]
        return cls_(**tool_call["args"])


def _extract_tool_calls_from_message(message: AIMessage) -> list[ToolCall]:
    """Extract tool calls from a list of content blocks."""
    if message.tool_calls:
        return message.tool_calls
    return extract_tool_calls(message.content)


def extract_tool_calls(content: str | list[str | dict]) -> list[ToolCall]:
    """Extract tool calls from a list of content blocks."""
    if isinstance(content, list):
        tool_calls = []
        for block in content:
            if isinstance(block, str):
                continue
            if block["type"] != "tool_use":
                continue
            tool_calls.append(
                tool_call(name=block["name"], args=block["input"], id=block["id"]),
            )
        return tool_calls
    return []

```

---

## High-Level Overview

**Module Description:**
Output parsers for Anthropic tool calls.

**Summary:**
- **Imports**: 11 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 4 function definitions

---

## Detailed Walkthrough

### Classes

#### `ToolsOutputParser` (line 14)

Output parser for tool calls.

**Methods**: `parse_result`, `_pydantic_parse`

### Functions

#### `_extract_tool_calls_from_message(message)` (line 73)

Extract tool calls from a list of content blocks.

#### `extract_tool_calls(content)` (line 80)

Extract tool calls from a list of content blocks.

#### `parse_result(self, result)` (line 28)

Parse a list of candidate model Generations into a specific format.

Args:
    result: A list of `Generation` to be parsed. The Generations are assumed
        to be different candidate outputs for a single model input.
    partial: (Not used) Whether the result is a partial result. If `True`, the
        parser may return a partial result, which may not be complete or valid.

Returns:
    Structured output.

#### `_pydantic_parse(self, tool_call)` (line 66)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.ToolCall`
- `langchain_core.messages.tool.tool_call`
- `langchain_core.output_parsers.BaseGenerationOutputParser`
- `langchain_core.outputs.ChatGeneration`
- `langchain_core.outputs.Generation`
- `pydantic.BaseModel`
- `pydantic.ConfigDict`
- `typing.Any`
- `typing.cast`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/anthropic/langchain_anthropic/output_parsers_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
