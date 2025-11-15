# File Documentation: libs/partners/fireworks/langchain_fireworks/version.py

## File Metadata

- **Path**: `libs/partners/fireworks/langchain_fireworks/version.py`
- **Filename**: `version.py`
- **Extension**: `.py`
- **Size**: 233 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/fireworks/langchain_fireworks/version.py`.

## Original Source

```py
"""Main entrypoint into package."""

from importlib import metadata

try:
    __version__ = metadata.version(__package__)
except metadata.PackageNotFoundError:
    # Case where package metadata is not available.
    __version__ = ""

```

## High-Level Overview

**File**: `libs/partners/fireworks/langchain_fireworks/version.py`

This file contains 10 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib import metadata`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/fireworks/langchain_fireworks/version.py](../../../../libs/partners/fireworks/langchain_fireworks/version.py)
- **Keyword Index**: [version.py_kw.md](./version.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

