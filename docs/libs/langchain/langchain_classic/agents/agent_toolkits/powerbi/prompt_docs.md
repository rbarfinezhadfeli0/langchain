# Documentation: prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/powerbi/prompt.py`
- **Type**: .py
- **Size**: 1092 bytes
- **Lines**: 37

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.agent_toolkits.powerbi.prompt import (
        POWERBI_CHAT_PREFIX,
        POWERBI_CHAT_SUFFIX,
        POWERBI_PREFIX,
        POWERBI_SUFFIX,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "POWERBI_CHAT_PREFIX": "langchain_community.agent_toolkits.powerbi.prompt",
    "POWERBI_CHAT_SUFFIX": "langchain_community.agent_toolkits.powerbi.prompt",
    "POWERBI_PREFIX": "langchain_community.agent_toolkits.powerbi.prompt",
    "POWERBI_SUFFIX": "langchain_community.agent_toolkits.powerbi.prompt",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "POWERBI_CHAT_PREFIX",
    "POWERBI_CHAT_SUFFIX",
    "POWERBI_PREFIX",
    "POWERBI_SUFFIX",
]

```

## Overview

This is a Python source file: `prompt.py`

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

Look for tests in `tests/` directories matching `test_prompt.py` or `libs_langchain_langchain_classic_agents_agent_toolkits_powerbi_prompt_test.py`
