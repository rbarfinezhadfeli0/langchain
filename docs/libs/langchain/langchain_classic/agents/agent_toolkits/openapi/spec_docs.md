# Documentation: spec.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/openapi/spec.py`
- **Type**: .py
- **Size**: 841 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.agent_toolkits.openapi.spec import (
        ReducedOpenAPISpec,
        reduce_openapi_spec,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "ReducedOpenAPISpec": "langchain_community.agent_toolkits.openapi.spec",
    "reduce_openapi_spec": "langchain_community.agent_toolkits.openapi.spec",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "ReducedOpenAPISpec",
    "reduce_openapi_spec",
]

```

## Overview

This is a Python source file: `spec.py`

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

Look for tests in `tests/` directories matching `test_spec.py` or `libs_langchain_langchain_classic_agents_agent_toolkits_openapi_spec_test.py`
