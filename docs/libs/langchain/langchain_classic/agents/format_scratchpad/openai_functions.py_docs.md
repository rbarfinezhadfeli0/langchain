# File Documentation: libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py`
- **Filename**: `openai_functions.py`
- **Extension**: `.py`
- **Size**: 2,722 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py`.

## Original Source

```py
import json
import logging
from collections.abc import Sequence
from typing import Any

from langchain_core.agents import AgentAction, AgentActionMessageLog
from langchain_core.messages import AIMessage, BaseMessage, FunctionMessage

_logger = logging.getLogger(__name__)


def _convert_agent_action_to_messages(
    agent_action: AgentAction,
    observation: str,
) -> list[BaseMessage]:
    """Convert an agent action to a message.

    This code is used to reconstruct the original AI message from the agent action.

    Args:
        agent_action: Agent action to convert.
        observation: The result of the tool invocation.

    Returns:
        AIMessage or the previous messages plus a FunctionMessage that corresponds to
            the original tool invocation
    """
    if isinstance(agent_action, AgentActionMessageLog):
        return [
            *list(agent_action.message_log),
            _create_function_message(agent_action, observation),
        ]
    return [AIMessage(content=agent_action.log)]


def _create_function_message(
    agent_action: AgentAction,
    observation: Any,
) -> FunctionMessage:
    """Convert agent action and observation into a function message.

    Args:
        agent_action: the tool invocation request from the agent.
        observation: the result of the tool invocation.

    Returns:
        FunctionMessage that corresponds to the original tool invocation.

    Raises:
        ValueError: if the observation cannot be converted to a string.
    """
    if not isinstance(observation, str):
        try:
            content = json.dumps(observation, ensure_ascii=False)
        except TypeError:
            content = str(observation)
        except Exception:
            _logger.exception("Unexpected error converting observation to string.")
            content = str(observation)
    else:
        content = observation
    return FunctionMessage(
        name=agent_action.tool,
        content=content,
    )


def format_to_openai_function_messages(
    intermediate_steps: Sequence[tuple[AgentAction, str]],
) -> list[BaseMessage]:
    """Convert (AgentAction, tool output) tuples into FunctionMessages.

    Args:
        intermediate_steps: Steps the LLM has taken to date, along with observations

    Returns:
        list of messages to send to the LLM for the next prediction
    Raises:
        ValueError: if the observation cannot be converted to a string.
    """
    messages = []

    for agent_action, observation in intermediate_steps:
        messages.extend(_convert_agent_action_to_messages(agent_action, observation))

    return messages


# Backwards compatibility
format_to_openai_functions = format_to_openai_function_messages

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py`

This file contains 91 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `json`
- `logging`
- `collections.abc import Sequence`
- `typing import Any`
- `langchain_core.agents import AgentAction, AgentActionMessageLog`
- `langchain_core.messages import AIMessage, BaseMessage, FunctionMessage`

#### Functions

This file defines the following functions:

- `_convert_agent_action_to_messages(
    agent_action: AgentAction,
    observation: str,
)`
- `_create_function_message(
    agent_action: AgentAction,
    observation: Any,
)`
- `format_to_openai_function_messages(
    intermediate_steps: Sequence[tuple[AgentAction, str]],
)`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py](../../../../../libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py)
- **Keyword Index**: [openai_functions.py_kw.md](./openai_functions.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

