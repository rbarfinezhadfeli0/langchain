# Documentation: text_analytics_health.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/azure_cognitive_services/text_analytics_health.py`
- **Type**: .py
- **Size**: 681 bytes
- **Lines**: 24

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import AzureCogsTextAnalyticsHealthTool

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"AzureCogsTextAnalyticsHealthTool": "langchain_community.tools"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AzureCogsTextAnalyticsHealthTool",
]

```

## Overview

This is a Python source file: `text_analytics_health.py`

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

Look for tests in `tests/` directories matching `test_text_analytics_health.py` or `libs_langchain_langchain_classic_tools_azure_cognitive_services_text_analytics_health_test.py`
