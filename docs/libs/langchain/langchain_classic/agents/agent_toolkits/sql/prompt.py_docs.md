# File Documentation: libs/langchain/langchain_classic/agents/agent_toolkits/sql/prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/sql/prompt.py`
- **Filename**: `prompt.py`
- **Extension**: `.py`
- **Size**: 904 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/agent_toolkits/sql/prompt.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.agent_toolkits.sql.prompt import (
        SQL_FUNCTIONS_SUFFIX,
        SQL_PREFIX,
        SQL_SUFFIX,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "SQL_PREFIX": "langchain_community.agent_toolkits.sql.prompt",
    "SQL_SUFFIX": "langchain_community.agent_toolkits.sql.prompt",
    "SQL_FUNCTIONS_SUFFIX": "langchain_community.agent_toolkits.sql.prompt",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = ["SQL_FUNCTIONS_SUFFIX", "SQL_PREFIX", "SQL_SUFFIX"]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/agent_toolkits/sql/prompt.py`

This file contains 30 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/agent_toolkits/sql/prompt.py](../../../../../../libs/langchain/langchain_classic/agents/agent_toolkits/sql/prompt.py)
- **Keyword Index**: [prompt.py_kw.md](./prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

