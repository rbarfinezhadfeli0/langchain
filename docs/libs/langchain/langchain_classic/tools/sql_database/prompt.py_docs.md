# File Documentation: libs/langchain/langchain_classic/tools/sql_database/prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/sql_database/prompt.py`
- **Filename**: `prompt.py`
- **Extension**: `.py`
- **Size**: 513 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/sql_database/prompt.py`.

## Original Source

```py
"""For backwards compatibility."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.sql_database.prompt import QUERY_CHECKER


_importer = create_importer(
    __package__,
    deprecated_lookups={
        "QUERY_CHECKER": "langchain_community.tools.sql_database.prompt",
    },
)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _importer(name)


__all__ = ["QUERY_CHECKER"]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/sql_database/prompt.py`

This file contains 25 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/tools/sql_database/prompt.py](../../../../../libs/langchain/langchain_classic/tools/sql_database/prompt.py)
- **Keyword Index**: [prompt.py_kw.md](./prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

