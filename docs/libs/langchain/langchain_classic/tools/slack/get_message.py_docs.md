# File Documentation: libs/langchain/langchain_classic/tools/slack/get_message.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/slack/get_message.py`
- **Filename**: `get_message.py`
- **Extension**: `.py`
- **Size**: 824 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/slack/get_message.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import SlackGetMessage
    from langchain_community.tools.slack.get_message import SlackGetMessageSchema

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "SlackGetMessageSchema": "langchain_community.tools.slack.get_message",
    "SlackGetMessage": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "SlackGetMessage",
    "SlackGetMessageSchema",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/slack/get_message.py`

This file contains 29 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/tools/slack/get_message.py](../../../../../libs/langchain/langchain_classic/tools/slack/get_message.py)
- **Keyword Index**: [get_message.py_kw.md](./get_message.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

