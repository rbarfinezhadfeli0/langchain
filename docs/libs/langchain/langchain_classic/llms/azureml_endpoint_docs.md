# Documentation: azureml_endpoint.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/azureml_endpoint.py`
- **Type**: .py
- **Size**: 1657 bytes
- **Lines**: 49

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms import AzureMLOnlineEndpoint
    from langchain_community.llms.azureml_endpoint import (
        AzureMLEndpointClient,
        ContentFormatterBase,
        CustomOpenAIContentFormatter,
        DollyContentFormatter,
        GPT2ContentFormatter,
        HFContentFormatter,
        OSSContentFormatter,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "AzureMLEndpointClient": "langchain_community.llms.azureml_endpoint",
    "ContentFormatterBase": "langchain_community.llms.azureml_endpoint",
    "GPT2ContentFormatter": "langchain_community.llms.azureml_endpoint",
    "OSSContentFormatter": "langchain_community.llms.azureml_endpoint",
    "HFContentFormatter": "langchain_community.llms.azureml_endpoint",
    "DollyContentFormatter": "langchain_community.llms.azureml_endpoint",
    "CustomOpenAIContentFormatter": "langchain_community.llms.azureml_endpoint",
    "AzureMLOnlineEndpoint": "langchain_community.llms",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AzureMLEndpointClient",
    "AzureMLOnlineEndpoint",
    "ContentFormatterBase",
    "CustomOpenAIContentFormatter",
    "DollyContentFormatter",
    "GPT2ContentFormatter",
    "HFContentFormatter",
    "OSSContentFormatter",
]

```

## Overview

This is a Python source file: `azureml_endpoint.py`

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

Look for tests in `tests/` directories matching `test_azureml_endpoint.py` or `libs_langchain_langchain_classic_llms_azureml_endpoint_test.py`
