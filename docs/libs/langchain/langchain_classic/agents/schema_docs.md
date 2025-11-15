# Documentation: schema.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/schema.py`
- **Type**: .py
- **Size**: 1219 bytes
- **Lines**: 38

## Original Source

```py
from typing import Any

from langchain_core.agents import AgentAction
from langchain_core.prompts.chat import ChatPromptTemplate
from typing_extensions import override


class AgentScratchPadChatPromptTemplate(ChatPromptTemplate):
    """Chat prompt template for the agent scratchpad."""

    @classmethod
    @override
    def is_lc_serializable(cls) -> bool:
        return False

    def _construct_agent_scratchpad(
        self,
        intermediate_steps: list[tuple[AgentAction, str]],
    ) -> str:
        if len(intermediate_steps) == 0:
            return ""
        thoughts = ""
        for action, observation in intermediate_steps:
            thoughts += action.log
            thoughts += f"\nObservation: {observation}\nThought: "
        return (
            f"This was your previous work "
            f"(but I haven't seen any of it! I only see what "
            f"you return as final answer):\n{thoughts}"
        )

    def _merge_partial_and_user_variables(self, **kwargs: Any) -> dict[str, Any]:
        intermediate_steps = kwargs.pop("intermediate_steps")
        kwargs["agent_scratchpad"] = self._construct_agent_scratchpad(
            intermediate_steps,
        )
        return kwargs

```

## Overview

This is a Python source file: `schema.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Chat prompt template for the agent scratchpad.

## Detailed Analysis

### Classes

#### `AgentScratchPadChatPromptTemplate`
- Inherits from: `ChatPromptTemplate`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_schema.py` or `libs_langchain_langchain_classic_agents_schema_test.py`
