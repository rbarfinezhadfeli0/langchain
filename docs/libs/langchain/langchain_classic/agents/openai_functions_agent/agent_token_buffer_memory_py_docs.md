# Documentation: libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py`
- **Type**: .py
- **Size**: 3650 bytes (3.56 KB)
- **Lines**: 100
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Memory used to save agent output AND intermediate steps."""

from typing import Any

from langchain_core.language_models import BaseLanguageModel
from langchain_core.messages import BaseMessage, get_buffer_string
from typing_extensions import override

from langchain_classic.agents.format_scratchpad import (
    format_to_openai_function_messages,
    format_to_tool_messages,
)
from langchain_classic.memory.chat_memory import BaseChatMemory


class AgentTokenBufferMemory(BaseChatMemory):
    """Memory used to save agent output AND intermediate steps.

    Args:
        human_prefix: Prefix for human messages.
        ai_prefix: Prefix for AI messages.
        llm: Language model.
        memory_key: Key to save memory under.
        max_token_limit: Maximum number of tokens to keep in the buffer.
            Once the buffer exceeds this many tokens, the oldest
            messages will be pruned.
        return_messages: Whether to return messages.
        output_key: Key to save output under.
        intermediate_steps_key: Key to save intermediate steps under.
        format_as_tools: Whether to format as tools.
    """

    human_prefix: str = "Human"
    ai_prefix: str = "AI"
    llm: BaseLanguageModel
    memory_key: str = "history"
    max_token_limit: int = 12000
    """The max number of tokens to keep in the buffer.
    Once the buffer exceeds this many tokens, the oldest messages will be pruned."""
    return_messages: bool = True
    output_key: str = "output"
    intermediate_steps_key: str = "intermediate_steps"
    format_as_tools: bool = False

    @property
    def buffer(self) -> list[BaseMessage]:
        """String buffer of memory."""
        return self.chat_memory.messages

    @property
    def memory_variables(self) -> list[str]:
        """Always return list of memory variables."""
        return [self.memory_key]

    @override
    def load_memory_variables(self, inputs: dict[str, Any]) -> dict[str, Any]:
        """Return history buffer.

        Args:
            inputs: Inputs to the agent.

        Returns:
            A dictionary with the history buffer.
        """
        if self.return_messages:
            final_buffer: Any = self.buffer
        else:
            final_buffer = get_buffer_string(
                self.buffer,
                human_prefix=self.human_prefix,
                ai_prefix=self.ai_prefix,
            )
        return {self.memory_key: final_buffer}

    def save_context(self, inputs: dict[str, Any], outputs: dict[str, Any]) -> None:
        """Save context from this conversation to buffer. Pruned.

        Args:
            inputs: Inputs to the agent.
            outputs: Outputs from the agent.
        """
        input_str, output_str = self._get_input_output(inputs, outputs)
        self.chat_memory.add_messages(input_str)  # type: ignore[arg-type]
        format_to_messages = (
            format_to_tool_messages
            if self.format_as_tools
            else format_to_openai_function_messages
        )
        steps = format_to_messages(outputs[self.intermediate_steps_key])
        for msg in steps:
            self.chat_memory.add_message(msg)
        self.chat_memory.add_messages(output_str)  # type: ignore[arg-type]
        # Prune buffer if it exceeds max token limit
        buffer = self.chat_memory.messages
        curr_buffer_length = self.llm.get_num_tokens_from_messages(buffer)
        if curr_buffer_length > self.max_token_limit:
            while curr_buffer_length > self.max_token_limit:
                buffer.pop(0)
                curr_buffer_length = self.llm.get_num_tokens_from_messages(buffer)

```

---

## High-Level Overview

**Module Description:**
Memory used to save agent output AND intermediate steps.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 4 function definitions

---

## Detailed Walkthrough

### Classes

#### `AgentTokenBufferMemory` (line 16)

Memory used to save agent output AND intermediate steps.

Args:
    human_prefix: Prefix for human messages.
    ai_prefix: Prefix for AI messages.
    llm: Language model.
    memory_key: Key to save memory under.
    max_token_limit: Maximum number of tokens to keep in the buffer.
        Once the buffer exceeds this many tokens, the oldest
        messages will be pruned.
    return_messages: Whether to return messages.
    output_key: Key to save output under.
    intermediate_steps_key: Key

**Methods**: `buffer`, `memory_variables`, `load_memory_variables`, `save_context`

### Functions

#### `buffer(self)` (line 46)

String buffer of memory.

#### `memory_variables(self)` (line 51)

Always return list of memory variables.

#### `load_memory_variables(self, inputs)` (line 56)

Return history buffer.

Args:
    inputs: Inputs to the agent.

Returns:
    A dictionary with the history buffer.

#### `save_context(self, inputs, outputs)` (line 75)

Save context from this conversation to buffer. Pruned.

Args:
    inputs: Inputs to the agent.
    outputs: Outputs from the agent.

### Dependencies

**Imported modules:**
- `langchain_classic.agents.format_scratchpad.format_to_openai_function_messages`
- `langchain_classic.agents.format_scratchpad.format_to_tool_messages`
- `langchain_classic.memory.chat_memory.BaseChatMemory`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.messages.BaseMessage`
- `langchain_core.messages.get_buffer_string`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
