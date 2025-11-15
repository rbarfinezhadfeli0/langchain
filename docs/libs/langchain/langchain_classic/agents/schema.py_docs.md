# File Documentation: libs/langchain/langchain_classic/agents/schema.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/schema.py`
- **Filename**: `schema.py`
- **Extension**: `.py`
- **Size**: 1,219 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/schema.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/schema.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.agents import AgentAction`
- `langchain_core.prompts.chat import ChatPromptTemplate`
- `typing_extensions import override`

#### Classes

This file defines the following classes:

- `AgentScratchPadChatPromptTemplate`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/schema.py](../../../../libs/langchain/langchain_classic/agents/schema.py)
- **Keyword Index**: [schema.py_kw.md](./schema.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

