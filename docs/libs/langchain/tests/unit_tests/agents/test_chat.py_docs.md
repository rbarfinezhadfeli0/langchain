# File Documentation: libs/langchain/tests/unit_tests/agents/test_chat.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/test_chat.py`
- **Filename**: `test_chat.py`
- **Extension**: `.py`
- **Size**: 1,117 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/test_chat.py`.

## Original Source

```py
"""Unittests for langchain.agents.chat package."""

from langchain_core.agents import AgentAction

from langchain_classic.agents.chat.output_parser import ChatOutputParser

output_parser = ChatOutputParser()


def get_action_and_input(text: str) -> tuple[str, str]:
    output = output_parser.parse(text)
    if isinstance(output, AgentAction):
        return output.tool, str(output.tool_input)
    return "Final Answer", output.return_values["output"]


def test_parse_with_language() -> None:
    llm_output = """I can use the `foo` tool to achieve the goal.

    Action:
    ```json
    {
      "action": "foo",
      "action_input": "bar"
    }
    ```
    """
    action, action_input = get_action_and_input(llm_output)
    assert action == "foo"
    assert action_input == "bar"


def test_parse_without_language() -> None:
    llm_output = """I can use the `foo` tool to achieve the goal.

    Action:
    ```
    {
      "action": "foo",
      "action_input": "bar"
    }
    ```
    """
    action, action_input = get_action_and_input(llm_output)
    assert action == "foo"
    assert action_input == "bar"

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/test_chat.py`

This file contains 47 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction`
- `langchain_classic.agents.chat.output_parser import ChatOutputParser`

#### Functions

This file defines the following functions:

- `get_action_and_input(text: str)`
- `test_parse_with_language()`
- `test_parse_without_language()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/test_chat.py](../../../../../libs/langchain/tests/unit_tests/agents/test_chat.py)
- **Keyword Index**: [test_chat.py_kw.md](./test_chat.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

