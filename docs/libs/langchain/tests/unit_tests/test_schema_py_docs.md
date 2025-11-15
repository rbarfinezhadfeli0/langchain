# Documentation: libs/langchain/tests/unit_tests/test_schema.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/test_schema.py`
- **Type**: .py
- **Size**: 3441 bytes (3.36 KB)
- **Lines**: 109
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test formatting functionality."""

import pytest
from langchain_core.agents import AgentAction, AgentActionMessageLog, AgentFinish
from langchain_core.documents import Document
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    ChatMessage,
    ChatMessageChunk,
    FunctionMessage,
    FunctionMessageChunk,
    HumanMessage,
    HumanMessageChunk,
    SystemMessage,
    SystemMessageChunk,
    ToolMessage,
)
from langchain_core.outputs import ChatGeneration, ChatGenerationChunk, Generation
from langchain_core.prompt_values import ChatPromptValueConcrete, StringPromptValue
from pydantic import RootModel, ValidationError


@pytest.mark.xfail(reason="TODO: FIX BEFORE 0.3 RELEASE")
def test_serialization_of_wellknown_objects() -> None:
    """Test that pydantic is able to serialize and deserialize well known objects."""
    well_known_lc_object = RootModel[
        Document
        | HumanMessage
        | SystemMessage
        | ChatMessage
        | FunctionMessage
        | FunctionMessageChunk
        | AIMessage
        | HumanMessageChunk
        | SystemMessageChunk
        | ChatMessageChunk
        | AIMessageChunk
        | StringPromptValue
        | ChatPromptValueConcrete
        | AgentFinish
        | AgentAction
        | AgentActionMessageLog
        | ChatGeneration
        | Generation
        | ChatGenerationChunk,
    ]

    lc_objects = [
        HumanMessage(content="human"),
        HumanMessageChunk(content="human"),
        AIMessage(content="ai"),
        AIMessageChunk(content="ai"),
        SystemMessage(content="sys"),
        SystemMessageChunk(content="sys"),
        FunctionMessage(
            name="func",
            content="func",
        ),
        FunctionMessageChunk(
            name="func",
            content="func",
        ),
        ChatMessage(
            role="human",
            content="human",
        ),
        ChatMessageChunk(
            role="human",
            content="human",
        ),
        StringPromptValue(text="hello"),
        ChatPromptValueConcrete(messages=[AIMessage(content="foo")]),
        ChatPromptValueConcrete(messages=[HumanMessage(content="human")]),
        ChatPromptValueConcrete(
            messages=[ToolMessage(content="foo", tool_call_id="bar")],
        ),
        ChatPromptValueConcrete(messages=[SystemMessage(content="foo")]),
        Document(page_content="hello"),
        AgentFinish(return_values={}, log=""),
        AgentAction(tool="tool", tool_input="input", log=""),
        AgentActionMessageLog(
            tool="tool",
            tool_input="input",
            log="",
            message_log=[HumanMessage(content="human")],
        ),
        Generation(
            text="hello",
            generation_info={"info": "info"},
        ),
        ChatGeneration(
            message=HumanMessage(content="human"),
        ),
        ChatGenerationChunk(
            message=HumanMessageChunk(content="cat"),
        ),
    ]

    for lc_object in lc_objects:
        d = lc_object.model_dump()
        assert "type" in d, f"Missing key `type` for {type(lc_object)}"
        obj1 = well_known_lc_object.model_validate(d)
        assert type(obj1.root) is type(lc_object), f"failed for {type(lc_object)}"

    with pytest.raises((TypeError, ValidationError)):
        # Make sure that specifically validation error is raised
        well_known_lc_object.model_validate({})

```

---

## High-Level Overview

**Module Description:**
Test formatting functionality.

**Summary:**
- **Imports**: 23 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 1 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_serialization_of_wellknown_objects()` (line 25)

Test that pydantic is able to serialize and deserialize well known objects.

### Dependencies

**Imported modules:**
- `langchain_core.agents.AgentAction`
- `langchain_core.agents.AgentActionMessageLog`
- `langchain_core.agents.AgentFinish`
- `langchain_core.documents.Document`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.AIMessageChunk`
- `langchain_core.messages.ChatMessage`
- `langchain_core.messages.ChatMessageChunk`
- `langchain_core.messages.FunctionMessage`
- `langchain_core.messages.FunctionMessageChunk`
- `langchain_core.messages.HumanMessage`
- `langchain_core.messages.HumanMessageChunk`
- `langchain_core.messages.SystemMessage`
- `langchain_core.messages.SystemMessageChunk`
- `langchain_core.messages.ToolMessage`
- `langchain_core.outputs.ChatGeneration`
- `langchain_core.outputs.ChatGenerationChunk`
- `langchain_core.outputs.Generation`
- `langchain_core.prompt_values.ChatPromptValueConcrete`
- `langchain_core.prompt_values.StringPromptValue`
- `pydantic.RootModel`
- `pydantic.ValidationError`
- `pytest`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/test_schema.py`

---

## Security & Performance Notes

📝 **Note**: Contains TODO or FIXME comments

---

*Generated by World's Best Repo Book Generator v1.0.0*
