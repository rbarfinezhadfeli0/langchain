# File Documentation: libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner.py`
- **Filename**: `planner.py`
- **Extension**: `.py`
- **Size**: 1,607 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.agent_toolkits.openapi.planner import (
        RequestsDeleteToolWithParsing,
        RequestsGetToolWithParsing,
        RequestsPatchToolWithParsing,
        RequestsPostToolWithParsing,
        RequestsPutToolWithParsing,
        create_openapi_agent,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "RequestsGetToolWithParsing": (
        "langchain_community.agent_toolkits.openapi.planner"
    ),
    "RequestsPostToolWithParsing": (
        "langchain_community.agent_toolkits.openapi.planner"
    ),
    "RequestsPatchToolWithParsing": (
        "langchain_community.agent_toolkits.openapi.planner"
    ),
    "RequestsPutToolWithParsing": (
        "langchain_community.agent_toolkits.openapi.planner"
    ),
    "RequestsDeleteToolWithParsing": (
        "langchain_community.agent_toolkits.openapi.planner"
    ),
    "create_openapi_agent": "langchain_community.agent_toolkits.openapi.planner",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "RequestsDeleteToolWithParsing",
    "RequestsGetToolWithParsing",
    "RequestsPatchToolWithParsing",
    "RequestsPostToolWithParsing",
    "RequestsPutToolWithParsing",
    "create_openapi_agent",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner.py`

This file contains 53 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner.py](../../../../../../libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner.py)
- **Keyword Index**: [planner.py_kw.md](./planner.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

