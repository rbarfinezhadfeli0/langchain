# File Documentation: libs/core/langchain_core/env.py

## File Metadata

- **Path**: `libs/core/langchain_core/env.py`
- **Filename**: `env.py`
- **Extension**: `.py`
- **Size**: 598 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/env.py`.

## Original Source

```py
"""Utilities for getting information about the runtime environment."""

import platform
from functools import lru_cache

from langchain_core import __version__


@lru_cache(maxsize=1)
def get_runtime_environment() -> dict:
    """Get information about the LangChain runtime environment.

    Returns:
        A dictionary with information about the runtime environment.
    """
    return {
        "library_version": __version__,
        "library": "langchain-core",
        "platform": platform.platform(),
        "runtime": "python",
        "runtime_version": platform.python_version(),
    }

```

## High-Level Overview

**File**: `libs/core/langchain_core/env.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `platform`
- `functools import lru_cache`
- `langchain_core import __version__`

#### Functions

This file defines the following functions:

- `get_runtime_environment()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/env.py](../../../libs/core/langchain_core/env.py)
- **Keyword Index**: [env.py_kw.md](./env.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

