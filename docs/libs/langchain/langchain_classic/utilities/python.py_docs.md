# File Documentation: libs/langchain/langchain_classic/utilities/python.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/utilities/python.py`
- **Filename**: `python.py`
- **Extension**: `.py`
- **Size**: 563 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/utilities/python.py`.

## Original Source

```py
"""For backwards compatibility."""

from typing import Any

from langchain_classic._api import create_importer

# Code has been removed from the community package as well.
# We'll proxy to community package, which will raise an appropriate exception,
# but we'll not include this in __all__, so it won't be listed as importable.

_importer = create_importer(
    __package__,
    deprecated_lookups={"PythonREPL": "langchain_community.utilities.python"},
)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _importer(name)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/utilities/python.py`

This file contains 20 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/utilities/python.py](../../../../libs/langchain/langchain_classic/utilities/python.py)
- **Keyword Index**: [python.py_kw.md](./python.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

