# File Documentation: libs/core/langchain_core/utils/strings.py

## File Metadata

- **Path**: `libs/core/langchain_core/utils/strings.py`
- **Filename**: `strings.py`
- **Extension**: `.py`
- **Size**: 1,721 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/utils/strings.py`.

## Original Source

```py
"""String utilities."""

from typing import Any


def stringify_value(val: Any) -> str:
    """Stringify a value.

    Args:
        val: The value to stringify.

    Returns:
        The stringified value.
    """
    if isinstance(val, str):
        return val
    if isinstance(val, dict):
        return "\n" + stringify_dict(val)
    if isinstance(val, list):
        return "\n".join(stringify_value(v) for v in val)
    return str(val)


def stringify_dict(data: dict) -> str:
    """Stringify a dictionary.

    Args:
        data: The dictionary to stringify.

    Returns:
        The stringified dictionary.
    """
    return "".join(f"{key}: {stringify_value(value)}\n" for key, value in data.items())


def comma_list(items: list[Any]) -> str:
    """Convert a list to a comma-separated string.

    Args:
        items: The list to convert.

    Returns:
        The comma-separated string.
    """
    return ", ".join(str(item) for item in items)


def sanitize_for_postgres(text: str, replacement: str = "") -> str:
    r"""Sanitize text by removing NUL bytes that are incompatible with PostgreSQL.

    PostgreSQL text fields cannot contain NUL (0x00) bytes, which can cause
    psycopg.DataError when inserting documents. This function removes or replaces
    such characters to ensure compatibility.

    Args:
        text: The text to sanitize.
        replacement: String to replace NUL bytes with.

    Returns:
        The sanitized text with NUL bytes removed or replaced.

    Example:
        >>> sanitize_for_postgres("Hello\\x00world")
        'Helloworld'
        >>> sanitize_for_postgres("Hello\\x00world", " ")
        'Hello world'
    """
    return text.replace("\x00", replacement)

```

## High-Level Overview

**File**: `libs/core/langchain_core/utils/strings.py`

This file contains 69 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`

#### Functions

This file defines the following functions:

- `stringify_value(val: Any)`
- `stringify_dict(data: dict)`
- `comma_list(items: list[Any])`
- `sanitize_for_postgres(text: str, replacement: str = "")`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/utils/strings.py](../../../../libs/core/langchain_core/utils/strings.py)
- **Keyword Index**: [strings.py_kw.md](./strings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

