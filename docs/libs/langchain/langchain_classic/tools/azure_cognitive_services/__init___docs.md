# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/azure_cognitive_services/__init__.py`
- **Type**: .py
- **Size**: 1267 bytes
- **Lines**: 42

## Original Source

```py
"""Azure Cognitive Services Tools."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import (
        AzureCogsFormRecognizerTool,
        AzureCogsImageAnalysisTool,
        AzureCogsSpeech2TextTool,
        AzureCogsText2SpeechTool,
        AzureCogsTextAnalyticsHealthTool,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "AzureCogsImageAnalysisTool": "langchain_community.tools",
    "AzureCogsFormRecognizerTool": "langchain_community.tools",
    "AzureCogsSpeech2TextTool": "langchain_community.tools",
    "AzureCogsText2SpeechTool": "langchain_community.tools",
    "AzureCogsTextAnalyticsHealthTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AzureCogsFormRecognizerTool",
    "AzureCogsImageAnalysisTool",
    "AzureCogsSpeech2TextTool",
    "AzureCogsText2SpeechTool",
    "AzureCogsTextAnalyticsHealthTool",
]

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Azure Cognitive Services Tools.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_tools_azure_cognitive_services___init___test.py`
