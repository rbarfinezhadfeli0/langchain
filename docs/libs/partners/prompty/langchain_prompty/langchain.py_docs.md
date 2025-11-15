# File Documentation: libs/partners/prompty/langchain_prompty/langchain.py

## File Metadata

- **Path**: `libs/partners/prompty/langchain_prompty/langchain.py`
- **Filename**: `langchain.py`
- **Extension**: `.py`
- **Size**: 1,257 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/prompty/langchain_prompty/langchain.py`.

## Original Source

```py
from typing import Any

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import Runnable, RunnableLambda

from .parsers import RoleMap
from .utils import load, prepare


def create_chat_prompt(
    path: str,
    input_name_agent_scratchpad: str = "agent_scratchpad",
) -> Runnable[dict[str, Any], ChatPromptTemplate]:
    """Create a chat prompt from a LangChain schema."""

    def runnable_chat_lambda(inputs: dict[str, Any]) -> ChatPromptTemplate:
        p = load(path)
        parsed = prepare(p, inputs)
        # Parsed messages have been templated
        # Convert to Message objects to avoid templating attempts in ChatPromptTemplate
        lc_messages = []
        for message in parsed:
            message_class = RoleMap.get_message_class(message["role"])
            lc_messages.append(message_class(content=message["content"]))

        lc_messages.append(
            MessagesPlaceholder(
                variable_name=input_name_agent_scratchpad, optional=True
            )  # type: ignore[arg-type]
        )
        lc_p = ChatPromptTemplate.from_messages(lc_messages)
        lc_p = lc_p.partial(**p.inputs)
        return lc_p

    return RunnableLambda(runnable_chat_lambda)

```

## High-Level Overview

**File**: `libs/partners/prompty/langchain_prompty/langchain.py`

This file contains 36 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder`
- `langchain_core.runnables import Runnable, RunnableLambda`
- `.parsers import RoleMap`
- `.utils import load, prepare`

#### Functions

This file defines the following functions:

- `create_chat_prompt(
    path: str,
    input_name_agent_scratchpad: str = "agent_scratchpad",
)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/prompty/langchain_prompty/langchain.py](../../../../libs/partners/prompty/langchain_prompty/langchain.py)
- **Keyword Index**: [langchain.py_kw.md](./langchain.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

