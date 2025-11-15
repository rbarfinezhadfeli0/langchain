# File Documentation: libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log_to_messages.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log_to_messages.py`
- **Filename**: `test_log_to_messages.py`
- **Extension**: `.py`
- **Size**: 1,862 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log_to_messages.py`.

## Original Source

```py
from langchain_core.agents import AgentAction
from langchain_core.messages import AIMessage, HumanMessage

from langchain_classic.agents.format_scratchpad.log_to_messages import (
    format_log_to_messages,
)


def test_single_intermediate_step_default_response() -> None:
    intermediate_steps = [
        (AgentAction(tool="Tool1", tool_input="input1", log="Log1"), "Observation1"),
    ]
    expected_result = [AIMessage(content="Log1"), HumanMessage(content="Observation1")]
    assert format_log_to_messages(intermediate_steps) == expected_result


def test_multiple_intermediate_steps_default_response() -> None:
    intermediate_steps = [
        (AgentAction(tool="Tool1", tool_input="input1", log="Log1"), "Observation1"),
        (AgentAction(tool="Tool2", tool_input="input2", log="Log2"), "Observation2"),
        (AgentAction(tool="Tool3", tool_input="input3", log="Log3"), "Observation3"),
    ]
    expected_result = [
        AIMessage(content="Log1"),
        HumanMessage(content="Observation1"),
        AIMessage(content="Log2"),
        HumanMessage(content="Observation2"),
        AIMessage(content="Log3"),
        HumanMessage(content="Observation3"),
    ]
    assert format_log_to_messages(intermediate_steps) == expected_result


def test_custom_template_tool_response() -> None:
    intermediate_steps = [
        (AgentAction(tool="Tool1", tool_input="input1", log="Log1"), "Observation1"),
    ]
    template_tool_response = "Response: {observation}"
    expected_result = [
        AIMessage(content="Log1"),
        HumanMessage(content="Response: Observation1"),
    ]
    assert (
        format_log_to_messages(
            intermediate_steps,
            template_tool_response=template_tool_response,
        )
        == expected_result
    )


def test_empty_steps() -> None:
    assert format_log_to_messages([]) == []

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log_to_messages.py`

This file contains 54 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction`
- `langchain_core.messages import AIMessage, HumanMessage`
- `langchain_classic.agents.format_scratchpad.log_to_messages import (`

#### Functions

This file defines the following functions:

- `test_single_intermediate_step_default_response()`
- `test_multiple_intermediate_steps_default_response()`
- `test_custom_template_tool_response()`
- `test_empty_steps()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log_to_messages.py](../../../../../../libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log_to_messages.py)
- **Keyword Index**: [test_log_to_messages.py_kw.md](./test_log_to_messages.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

