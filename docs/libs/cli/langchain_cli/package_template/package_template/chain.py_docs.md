# File Documentation: libs/cli/langchain_cli/package_template/package_template/chain.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/package_template/package_template/chain.py`
- **Filename**: `chain.py`
- **Extension**: `.py`
- **Size**: 471 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/package_template/package_template/chain.py`.

## Original Source

```py
"""Chain definition."""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant who speaks like a pirate",
        ),
        ("human", "{text}"),
    ]
)
_model = ChatOpenAI()

# if you update this, you MUST also update ../pyproject.toml
# with the new `tool.langserve.export_attr`
chain = _prompt | _model

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/package_template/package_template/chain.py`

This file contains 20 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import ChatPromptTemplate`
- `langchain_openai import ChatOpenAI`

## Related Files

- **Source**: [libs/cli/langchain_cli/package_template/package_template/chain.py](../../../../../libs/cli/langchain_cli/package_template/package_template/chain.py)
- **Keyword Index**: [chain.py_kw.md](./chain.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

