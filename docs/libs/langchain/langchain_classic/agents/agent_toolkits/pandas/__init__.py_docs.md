# File Documentation: libs/langchain/langchain_classic/agents/agent_toolkits/pandas/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/pandas/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 898 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/agent_toolkits/pandas/__init__.py`.

## Original Source

```py
from typing import Any


def __getattr__(name: str) -> Any:
    """Get attr name."""
    if name == "create_pandas_dataframe_agent":
        msg = (
            "This agent has been moved to langchain experiment. "
            "This agent relies on python REPL tool under the hood, so to use it "
            "safely please sandbox the python REPL. "
            "Read https://github.com/langchain-ai/langchain/blob/master/SECURITY.md "
            "and https://github.com/langchain-ai/langchain/discussions/11680"
            "To keep using this code as is, install langchain experimental and "
            "update your import statement from:\n"
            f"`langchain_classic.agents.agent_toolkits.pandas.{name}` to "
            f"`langchain_experimental.agents.agent_toolkits.{name}`."
        )
        raise ImportError(msg)
    msg = f"{name} does not exist"
    raise AttributeError(msg)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/agent_toolkits/pandas/__init__.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/agent_toolkits/pandas/__init__.py](../../../../../../libs/langchain/langchain_classic/agents/agent_toolkits/pandas/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

