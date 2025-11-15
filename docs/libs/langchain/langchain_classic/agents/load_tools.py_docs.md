# File Documentation: libs/langchain/langchain_classic/agents/load_tools.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/load_tools.py`
- **Filename**: `load_tools.py`
- **Extension**: `.py`
- **Size**: 299 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/load_tools.py`.

## Original Source

```py
from typing import Any

from langchain_classic._api import create_importer

_importer = create_importer(
    __package__,
    fallback_module="langchain_community.agent_toolkits.load_tools",
)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _importer(name)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/load_tools.py`

This file contains 14 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/load_tools.py](../../../../libs/langchain/langchain_classic/agents/load_tools.py)
- **Keyword Index**: [load_tools.py_kw.md](./load_tools.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

