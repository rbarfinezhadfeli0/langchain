# Documentation: tool.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/spark_sql/tool.py`
- **Type**: .py
- **Size**: 1072 bytes
- **Lines**: 40

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import (
        BaseSparkSQLTool,
        InfoSparkSQLTool,
        ListSparkSQLTool,
        QueryCheckerTool,
        QuerySparkSQLTool,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "BaseSparkSQLTool": "langchain_community.tools",
    "QuerySparkSQLTool": "langchain_community.tools",
    "InfoSparkSQLTool": "langchain_community.tools",
    "ListSparkSQLTool": "langchain_community.tools",
    "QueryCheckerTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BaseSparkSQLTool",
    "InfoSparkSQLTool",
    "ListSparkSQLTool",
    "QueryCheckerTool",
    "QuerySparkSQLTool",
]

```

## Overview

This is a Python source file: `tool.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Look up attributes dynamically.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_tool.py` or `libs_langchain_langchain_classic_tools_spark_sql_tool_test.py`
