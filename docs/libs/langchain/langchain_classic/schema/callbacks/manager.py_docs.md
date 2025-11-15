# File Documentation: libs/langchain/langchain_classic/schema/callbacks/manager.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/schema/callbacks/manager.py`
- **Filename**: `manager.py`
- **Extension**: `.py`
- **Size**: 1,467 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/schema/callbacks/manager.py`.

## Original Source

```py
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
    handle_event,
    trace_as_chain_group,
)
from langchain_core.tracers.context import (
    collect_runs,
    register_configure_hook,
    tracing_v2_enabled,
)
from langchain_core.utils.env import env_var_is_set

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
    "ParentRunManager",
    "RunManager",
    "collect_runs",
    "env_var_is_set",
    "handle_event",
    "register_configure_hook",
    "trace_as_chain_group",
    "tracing_v2_enabled",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/schema/callbacks/manager.py`

This file contains 54 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.callbacks.manager import (`
- `langchain_core.tracers.context import (`
- `langchain_core.utils.env import env_var_is_set`

## Related Files

- **Source**: [libs/langchain/langchain_classic/schema/callbacks/manager.py](../../../../../libs/langchain/langchain_classic/schema/callbacks/manager.py)
- **Keyword Index**: [manager.py_kw.md](./manager.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

