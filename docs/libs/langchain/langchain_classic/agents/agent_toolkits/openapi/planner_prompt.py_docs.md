# File Documentation: libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner_prompt.py`
- **Filename**: `planner_prompt.py`
- **Extension**: `.py`
- **Size**: 3,534 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner_prompt.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.agent_toolkits.openapi.planner_prompt import (
        API_CONTROLLER_PROMPT,
        API_CONTROLLER_TOOL_DESCRIPTION,
        API_CONTROLLER_TOOL_NAME,
        API_ORCHESTRATOR_PROMPT,
        API_PLANNER_PROMPT,
        API_PLANNER_TOOL_DESCRIPTION,
        API_PLANNER_TOOL_NAME,
        PARSING_DELETE_PROMPT,
        PARSING_GET_PROMPT,
        PARSING_PATCH_PROMPT,
        PARSING_POST_PROMPT,
        PARSING_PUT_PROMPT,
        REQUESTS_DELETE_TOOL_DESCRIPTION,
        REQUESTS_GET_TOOL_DESCRIPTION,
        REQUESTS_PATCH_TOOL_DESCRIPTION,
        REQUESTS_POST_TOOL_DESCRIPTION,
        REQUESTS_PUT_TOOL_DESCRIPTION,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "API_CONTROLLER_PROMPT": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "API_CONTROLLER_TOOL_DESCRIPTION": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "API_CONTROLLER_TOOL_NAME": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "API_ORCHESTRATOR_PROMPT": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "API_PLANNER_PROMPT": ("langchain_community.agent_toolkits.openapi.planner_prompt"),
    "API_PLANNER_TOOL_DESCRIPTION": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "API_PLANNER_TOOL_NAME": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "PARSING_DELETE_PROMPT": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "PARSING_GET_PROMPT": ("langchain_community.agent_toolkits.openapi.planner_prompt"),
    "PARSING_PATCH_PROMPT": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "PARSING_POST_PROMPT": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "PARSING_PUT_PROMPT": ("langchain_community.agent_toolkits.openapi.planner_prompt"),
    "REQUESTS_DELETE_TOOL_DESCRIPTION": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "REQUESTS_GET_TOOL_DESCRIPTION": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "REQUESTS_PATCH_TOOL_DESCRIPTION": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "REQUESTS_POST_TOOL_DESCRIPTION": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
    "REQUESTS_PUT_TOOL_DESCRIPTION": (
        "langchain_community.agent_toolkits.openapi.planner_prompt"
    ),
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "API_CONTROLLER_PROMPT",
    "API_CONTROLLER_TOOL_DESCRIPTION",
    "API_CONTROLLER_TOOL_NAME",
    "API_ORCHESTRATOR_PROMPT",
    "API_PLANNER_PROMPT",
    "API_PLANNER_TOOL_DESCRIPTION",
    "API_PLANNER_TOOL_NAME",
    "PARSING_DELETE_PROMPT",
    "PARSING_GET_PROMPT",
    "PARSING_PATCH_PROMPT",
    "PARSING_POST_PROMPT",
    "PARSING_PUT_PROMPT",
    "REQUESTS_DELETE_TOOL_DESCRIPTION",
    "REQUESTS_GET_TOOL_DESCRIPTION",
    "REQUESTS_PATCH_TOOL_DESCRIPTION",
    "REQUESTS_POST_TOOL_DESCRIPTION",
    "REQUESTS_PUT_TOOL_DESCRIPTION",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner_prompt.py`

This file contains 104 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner_prompt.py](../../../../../../libs/langchain/langchain_classic/agents/agent_toolkits/openapi/planner_prompt.py)
- **Keyword Index**: [planner_prompt.py_kw.md](./planner_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

