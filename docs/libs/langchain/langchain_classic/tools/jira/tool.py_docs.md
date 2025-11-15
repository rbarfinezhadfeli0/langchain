# File Documentation: libs/langchain/langchain_classic/tools/jira/tool.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/jira/tool.py`
- **Filename**: `tool.py`
- **Extension**: `.py`
- **Size**: 1,147 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/jira/tool.py`.

## Original Source

```py
"""This module provides dynamic access to deprecated Jira tools.

When attributes like `JiraAction` are accessed, they are redirected to their new
locations in `langchain_community.tools`. This ensures backward compatibility
while warning developers about deprecation.

Attributes:
    JiraAction (deprecated): Dynamically loaded from langchain_community.tools.
"""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import JiraAction

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"JiraAction": "langchain_community.tools"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Dynamically retrieve attributes from the updated module path.

    Args:
        name: The name of the attribute to import.

    Returns:
        The resolved attribute from the updated path.
    """
    return _import_attribute(name)


__all__ = [
    "JiraAction",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/jira/tool.py`

This file contains 41 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/tools/jira/tool.py](../../../../../libs/langchain/langchain_classic/tools/jira/tool.py)
- **Keyword Index**: [tool.py_kw.md](./tool.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

