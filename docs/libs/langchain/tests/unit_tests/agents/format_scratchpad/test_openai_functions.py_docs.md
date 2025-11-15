# File Documentation: libs/langchain/tests/unit_tests/agents/format_scratchpad/test_openai_functions.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_openai_functions.py`
- **Filename**: `test_openai_functions.py`
- **Extension**: `.py`
- **Size**: 2,010 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_openai_functions.py`.

## Original Source

```py
from langchain_core.agents import AgentActionMessageLog
from langchain_core.messages import AIMessage, FunctionMessage

from langchain_classic.agents.format_scratchpad.openai_functions import (
    format_to_openai_function_messages,
)


def test_calls_convert_agent_action_to_messages() -> None:
    additional_kwargs1 = {
        "function_call": {
            "name": "tool1",
            "arguments": "input1",
        },
    }
    message1 = AIMessage(content="", additional_kwargs=additional_kwargs1)
    action1 = AgentActionMessageLog(
        tool="tool1",
        tool_input="input1",
        log="log1",
        message_log=[message1],
    )
    additional_kwargs2 = {
        "function_call": {
            "name": "tool2",
            "arguments": "input2",
        },
    }
    message2 = AIMessage(content="", additional_kwargs=additional_kwargs2)
    action2 = AgentActionMessageLog(
        tool="tool2",
        tool_input="input2",
        log="log2",
        message_log=[message2],
    )

    additional_kwargs3 = {
        "function_call": {
            "name": "tool3",
            "arguments": "input3",
        },
    }
    message3 = AIMessage(content="", additional_kwargs=additional_kwargs3)
    action3 = AgentActionMessageLog(
        tool="tool3",
        tool_input="input3",
        log="log3",
        message_log=[message3],
    )

    intermediate_steps = [
        (action1, "observation1"),
        (action2, "observation2"),
        (action3, "observation3"),
    ]
    expected_messages = [
        message1,
        FunctionMessage(name="tool1", content="observation1"),
        message2,
        FunctionMessage(name="tool2", content="observation2"),
        message3,
        FunctionMessage(name="tool3", content="observation3"),
    ]
    output = format_to_openai_function_messages(intermediate_steps)
    assert output == expected_messages


def test_handles_empty_input_list() -> None:
    output = format_to_openai_function_messages([])
    assert output == []

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_openai_functions.py`

This file contains 71 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentActionMessageLog`
- `langchain_core.messages import AIMessage, FunctionMessage`
- `langchain_classic.agents.format_scratchpad.openai_functions import (`

#### Functions

This file defines the following functions:

- `test_calls_convert_agent_action_to_messages()`
- `test_handles_empty_input_list()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/format_scratchpad/test_openai_functions.py](../../../../../../libs/langchain/tests/unit_tests/agents/format_scratchpad/test_openai_functions.py)
- **Keyword Index**: [test_openai_functions.py_kw.md](./test_openai_functions.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

