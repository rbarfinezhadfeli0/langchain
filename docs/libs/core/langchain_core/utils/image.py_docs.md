# File Documentation: libs/core/langchain_core/utils/image.py

## File Metadata

- **Path**: `libs/core/langchain_core/utils/image.py`
- **Filename**: `image.py`
- **Extension**: `.py`
- **Size**: 532 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/utils/image.py`.

## Original Source

```py
"""Utilities for image processing."""

from typing import Any


def __getattr__(name: str) -> Any:
    if name in {"encode_image", "image_to_data_url"}:
        msg = (
            f"'{name}' has been removed for security reasons.\n\n"
            f"Usage of this utility in environments with user-input paths is a "
            f"security vulnerability. Out of an abundance of caution, the utility "
            f"has been removed to prevent possible misuse."
        )
        raise ValueError(msg)
    raise AttributeError(name)

```

## High-Level Overview

**File**: `libs/core/langchain_core/utils/image.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/utils/image.py](../../../../libs/core/langchain_core/utils/image.py)
- **Keyword Index**: [image.py_kw.md](./image.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

