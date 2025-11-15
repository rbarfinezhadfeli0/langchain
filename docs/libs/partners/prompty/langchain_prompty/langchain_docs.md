# Documentation: langchain.py

## File Metadata

- **Path**: `libs/partners/prompty/langchain_prompty/langchain.py`
- **Type**: .py
- **Size**: 1257 bytes
- **Lines**: 36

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

## Overview

This is a Python source file: `langchain.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Create a chat prompt from a LangChain schema.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_langchain.py` or `libs_partners_prompty_langchain_prompty_langchain_test.py`
