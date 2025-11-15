# Documentation: libs/core/langchain_core/callbacks/streaming_stdout.py

## File Metadata
- **Path**: `libs/core/langchain_core/callbacks/streaming_stdout.py`
- **Type**: .py
- **Size**: 4310 bytes (4.21 KB)
- **Lines**: 150
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Callback Handler streams to stdout on new llm token."""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING, Any

from typing_extensions import override

from langchain_core.callbacks.base import BaseCallbackHandler

if TYPE_CHECKING:
    from langchain_core.agents import AgentAction, AgentFinish
    from langchain_core.messages import BaseMessage
    from langchain_core.outputs import LLMResult


class StreamingStdOutCallbackHandler(BaseCallbackHandler):
    """Callback handler for streaming. Only works with LLMs that support streaming."""

    def on_llm_start(
        self, serialized: dict[str, Any], prompts: list[str], **kwargs: Any
    ) -> None:
        """Run when LLM starts running.

        Args:
            serialized: The serialized LLM.
            prompts: The prompts to run.
            **kwargs: Additional keyword arguments.
        """

    def on_chat_model_start(
        self,
        serialized: dict[str, Any],
        messages: list[list[BaseMessage]],
        **kwargs: Any,
    ) -> None:
        """Run when LLM starts running.

        Args:
            serialized: The serialized LLM.
            messages: The messages to run.
            **kwargs: Additional keyword arguments.
        """

    @override
    def on_llm_new_token(self, token: str, **kwargs: Any) -> None:
        """Run on new LLM token. Only available when streaming is enabled.

        Args:
            token: The new token.
            **kwargs: Additional keyword arguments.
        """
        sys.stdout.write(token)
        sys.stdout.flush()

    def on_llm_end(self, response: LLMResult, **kwargs: Any) -> None:
        """Run when LLM ends running.

        Args:
            response: The response from the LLM.
            **kwargs: Additional keyword arguments.
        """

    def on_llm_error(self, error: BaseException, **kwargs: Any) -> None:
        """Run when LLM errors.

        Args:
            error: The error that occurred.
            **kwargs: Additional keyword arguments.
        """

    def on_chain_start(
        self, serialized: dict[str, Any], inputs: dict[str, Any], **kwargs: Any
    ) -> None:
        """Run when a chain starts running.

        Args:
            serialized: The serialized chain.
            inputs: The inputs to the chain.
            **kwargs: Additional keyword arguments.
        """

    def on_chain_end(self, outputs: dict[str, Any], **kwargs: Any) -> None:
        """Run when a chain ends running.

        Args:
            outputs: The outputs of the chain.
            **kwargs: Additional keyword arguments.
        """

    def on_chain_error(self, error: BaseException, **kwargs: Any) -> None:
        """Run when chain errors.

        Args:
            error: The error that occurred.
            **kwargs: Additional keyword arguments.
        """

    def on_tool_start(
        self, serialized: dict[str, Any], input_str: str, **kwargs: Any
    ) -> None:
        """Run when the tool starts running.

        Args:
            serialized: The serialized tool.
            input_str: The input string.
            **kwargs: Additional keyword arguments.
        """

    def on_agent_action(self, action: AgentAction, **kwargs: Any) -> Any:
        """Run on agent action.

        Args:
            action: The agent action.
            **kwargs: Additional keyword arguments.
        """

    def on_tool_end(self, output: Any, **kwargs: Any) -> None:
        """Run when tool ends running.

        Args:
            output: The output of the tool.
            **kwargs: Additional keyword arguments.
        """

    def on_tool_error(self, error: BaseException, **kwargs: Any) -> None:
        """Run when tool errors.

        Args:
            error: The error that occurred.
            **kwargs: Additional keyword arguments.
        """

    def on_text(self, text: str, **kwargs: Any) -> None:
        """Run on an arbitrary text.

        Args:
            text: The text to print.
            **kwargs: Additional keyword arguments.
        """

    def on_agent_finish(self, finish: AgentFinish, **kwargs: Any) -> None:
        """Run on the agent end.

        Args:
            finish: The agent finish.
            **kwargs: Additional keyword arguments.
        """

```

---

## High-Level Overview

**Module Description:**
Callback Handler streams to stdout on new llm token.

**Summary:**
- **Imports**: 10 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 14 function definitions

---

## Detailed Walkthrough

### Classes

#### `StreamingStdOutCallbackHandler` (line 18)

Callback handler for streaming. Only works with LLMs that support streaming.

**Methods**: `on_llm_start`, `on_chat_model_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_chain_start`, `on_chain_end`, `on_chain_error`, `on_tool_start`, `on_agent_action`, `on_tool_end`, `on_tool_error`, `on_text`, `on_agent_finish`

### Functions

#### `on_llm_start(self, serialized, prompts)` (line 21)

Run when LLM starts running.

Args:
    serialized: The serialized LLM.
    prompts: The prompts to run.
    **kwargs: Additional keyword arguments.

#### `on_chat_model_start(self, serialized, messages)` (line 32)

Run when LLM starts running.

Args:
    serialized: The serialized LLM.
    messages: The messages to run.
    **kwargs: Additional keyword arguments.

#### `on_llm_new_token(self, token)` (line 47)

Run on new LLM token. Only available when streaming is enabled.

Args:
    token: The new token.
    **kwargs: Additional keyword arguments.

#### `on_llm_end(self, response)` (line 57)

Run when LLM ends running.

Args:
    response: The response from the LLM.
    **kwargs: Additional keyword arguments.

#### `on_llm_error(self, error)` (line 65)

Run when LLM errors.

Args:
    error: The error that occurred.
    **kwargs: Additional keyword arguments.

#### `on_chain_start(self, serialized, inputs)` (line 73)

Run when a chain starts running.

Args:
    serialized: The serialized chain.
    inputs: The inputs to the chain.
    **kwargs: Additional keyword arguments.

#### `on_chain_end(self, outputs)` (line 84)

Run when a chain ends running.

Args:
    outputs: The outputs of the chain.
    **kwargs: Additional keyword arguments.

#### `on_chain_error(self, error)` (line 92)

Run when chain errors.

Args:
    error: The error that occurred.
    **kwargs: Additional keyword arguments.

#### `on_tool_start(self, serialized, input_str)` (line 100)

Run when the tool starts running.

Args:
    serialized: The serialized tool.
    input_str: The input string.
    **kwargs: Additional keyword arguments.

#### `on_agent_action(self, action)` (line 111)

Run on agent action.

Args:
    action: The agent action.
    **kwargs: Additional keyword arguments.

#### `on_tool_end(self, output)` (line 119)

Run when tool ends running.

Args:
    output: The output of the tool.
    **kwargs: Additional keyword arguments.

#### `on_tool_error(self, error)` (line 127)

Run when tool errors.

Args:
    error: The error that occurred.
    **kwargs: Additional keyword arguments.

#### `on_text(self, text)` (line 135)

Run on an arbitrary text.

Args:
    text: The text to print.
    **kwargs: Additional keyword arguments.

#### `on_agent_finish(self, finish)` (line 143)

Run on the agent end.

Args:
    finish: The agent finish.
    **kwargs: Additional keyword arguments.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_core.agents.AgentAction`
- `langchain_core.agents.AgentFinish`
- `langchain_core.callbacks.base.BaseCallbackHandler`
- `langchain_core.messages.BaseMessage`
- `langchain_core.outputs.LLMResult`
- `sys`
- `typing.Any`
- `typing.TYPE_CHECKING`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/callbacks/streaming_stdout_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
