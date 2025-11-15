# Documentation: libs/langchain/langchain_classic/callbacks/manager.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/callbacks/manager.py`
- **Type**: .py
- **Size**: 2406 bytes (2.35 KB)
- **Lines**: 88
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

from typing import TYPE_CHECKING, Any

from langchain_core.callbacks import Callbacks
from langchain_core.callbacks.manager import (
    AsyncCallbackManager,
    AsyncCallbackManagerForChainGroup,
    AsyncCallbackManagerForChainRun,
    AsyncCallbackManagerForLLMRun,
    AsyncCallbackManagerForRetrieverRun,
    AsyncCallbackManagerForToolRun,
    AsyncParentRunManager,
    AsyncRunManager,
    BaseRunManager,
    CallbackManager,
    CallbackManagerForChainGroup,
    CallbackManagerForChainRun,
    CallbackManagerForLLMRun,
    CallbackManagerForRetrieverRun,
    CallbackManagerForToolRun,
    ParentRunManager,
    RunManager,
    ahandle_event,
    atrace_as_chain_group,
    handle_event,
    trace_as_chain_group,
)
from langchain_core.tracers.context import (
    collect_runs,
    tracing_v2_enabled,
)
from langchain_core.utils.env import env_var_is_set

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.callbacks.manager import (
        get_openai_callback,
        wandb_tracing_enabled,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "get_openai_callback": "langchain_community.callbacks.manager",
    "wandb_tracing_enabled": "langchain_community.callbacks.manager",
}

_import_attribute = create_importer(__file__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AsyncCallbackManager",
    "AsyncCallbackManagerForChainGroup",
    "AsyncCallbackManagerForChainRun",
    "AsyncCallbackManagerForLLMRun",
    "AsyncCallbackManagerForRetrieverRun",
    "AsyncCallbackManagerForToolRun",
    "AsyncParentRunManager",
    "AsyncRunManager",
    "BaseRunManager",
    "CallbackManager",
    "CallbackManagerForChainGroup",
    "CallbackManagerForChainRun",
    "CallbackManagerForLLMRun",
    "CallbackManagerForRetrieverRun",
    "CallbackManagerForToolRun",
    "Callbacks",
    "ParentRunManager",
    "RunManager",
    "ahandle_event",
    "atrace_as_chain_group",
    "collect_runs",
    "env_var_is_set",
    "get_openai_callback",
    "handle_event",
    "trace_as_chain_group",
    "tracing_v2_enabled",
    "wandb_tracing_enabled",
]

```

---

## High-Level Overview

**Module Description:**
Look up attributes dynamically.

**Summary:**
- **Imports**: 31 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 1 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(name)` (line 54)

Look up attributes dynamically.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_classic._api.create_importer`
- `langchain_community.callbacks.manager.get_openai_callback`
- `langchain_community.callbacks.manager.wandb_tracing_enabled`
- `langchain_core.callbacks.Callbacks`
- `langchain_core.callbacks.manager.AsyncCallbackManager`
- `langchain_core.callbacks.manager.AsyncCallbackManagerForChainGroup`
- `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`
- `langchain_core.callbacks.manager.AsyncCallbackManagerForLLMRun`
- `langchain_core.callbacks.manager.AsyncCallbackManagerForRetrieverRun`
- `langchain_core.callbacks.manager.AsyncCallbackManagerForToolRun`
- `langchain_core.callbacks.manager.AsyncParentRunManager`
- `langchain_core.callbacks.manager.AsyncRunManager`
- `langchain_core.callbacks.manager.BaseRunManager`
- `langchain_core.callbacks.manager.CallbackManager`
- `langchain_core.callbacks.manager.CallbackManagerForChainGroup`
- `langchain_core.callbacks.manager.CallbackManagerForChainRun`
- `langchain_core.callbacks.manager.CallbackManagerForLLMRun`
- `langchain_core.callbacks.manager.CallbackManagerForRetrieverRun`
- `langchain_core.callbacks.manager.CallbackManagerForToolRun`
- `langchain_core.callbacks.manager.ParentRunManager`
- `langchain_core.callbacks.manager.RunManager`
- `langchain_core.callbacks.manager.ahandle_event`
- `langchain_core.callbacks.manager.atrace_as_chain_group`
- `langchain_core.callbacks.manager.handle_event`
- `langchain_core.callbacks.manager.trace_as_chain_group`
- `langchain_core.tracers.context.collect_runs`
- `langchain_core.tracers.context.tracing_v2_enabled`
- `langchain_core.utils.env.env_var_is_set`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/callbacks/manager_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
