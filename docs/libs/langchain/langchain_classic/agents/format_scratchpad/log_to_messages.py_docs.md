# File Documentation: libs/langchain/langchain_classic/agents/format_scratchpad/log_to_messages.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/format_scratchpad/log_to_messages.py`
- **Filename**: `log_to_messages.py`
- **Extension**: `.py`
- **Size**: 943 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/format_scratchpad/log_to_messages.py`.

## Original Source

```py
from langchain_core.agents import AgentAction
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage


def format_log_to_messages(
    intermediate_steps: list[tuple[AgentAction, str]],
    template_tool_response: str = "{observation}",
) -> list[BaseMessage]:
    """Construct the scratchpad that lets the agent continue its thought process.

    Args:
        intermediate_steps: List of tuples of AgentAction and observation strings.
        template_tool_response: Template to format the observation with.
            Defaults to `"{observation}"`.

    Returns:
        The scratchpad.
    """
    thoughts: list[BaseMessage] = []
    for action, observation in intermediate_steps:
        thoughts.append(AIMessage(content=action.log))
        human_message = HumanMessage(
            content=template_tool_response.format(observation=observation),
        )
        thoughts.append(human_message)
    return thoughts

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/format_scratchpad/log_to_messages.py`

This file contains 27 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction`
- `langchain_core.messages import AIMessage, BaseMessage, HumanMessage`

#### Functions

This file defines the following functions:

- `format_log_to_messages(
    intermediate_steps: list[tuple[AgentAction, str]],
    template_tool_response: str = "{observation}",
)`

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/format_scratchpad/log_to_messages.py](../../../../../libs/langchain/langchain_classic/agents/format_scratchpad/log_to_messages.py)
- **Keyword Index**: [log_to_messages.py_kw.md](./log_to_messages.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

