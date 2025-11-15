# Documentation: prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/sql_database/prompt.py`
- **Type**: .py
- **Size**: 513 bytes
- **Lines**: 25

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

## Overview

This is a Python source file: `prompt.py`

- Contains function definitions
- Imports external modules

### Module Documentation

For backwards compatibility.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompt.py` or `libs_langchain_langchain_classic_tools_sql_database_prompt_test.py`
