# Documentation: chat_base.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/powerbi/chat_base.py`
- **Type**: .py
- **Size**: 726 bytes
- **Lines**: 28

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.agent_toolkits.powerbi.chat_base import (
        create_pbi_chat_agent,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "create_pbi_chat_agent": "langchain_community.agent_toolkits.powerbi.chat_base",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "create_pbi_chat_agent",
]

```

## Overview

This is a Python source file: `chat_base.py`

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

Look for tests in `tests/` directories matching `test_chat_base.py` or `libs_langchain_langchain_classic_agents_agent_toolkits_powerbi_chat_base_test.py`
