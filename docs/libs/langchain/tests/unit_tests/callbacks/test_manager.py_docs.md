# File Documentation: libs/langchain/tests/unit_tests/callbacks/test_manager.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/callbacks/test_manager.py`
- **Filename**: `test_manager.py`
- **Extension**: `.py`
- **Size**: 932 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/callbacks/test_manager.py`.

## Original Source

```py
from langchain_classic.callbacks.manager import __all__

EXPECTED_ALL = [
    "BaseRunManager",
    "RunManager",
    "ParentRunManager",
    "AsyncRunManager",
    "AsyncParentRunManager",
    "CallbackManagerForLLMRun",
    "AsyncCallbackManagerForLLMRun",
    "CallbackManagerForChainRun",
    "AsyncCallbackManagerForChainRun",
    "CallbackManagerForToolRun",
    "AsyncCallbackManagerForToolRun",
    "CallbackManagerForRetrieverRun",
    "AsyncCallbackManagerForRetrieverRun",
    "CallbackManager",
    "CallbackManagerForChainGroup",
    "AsyncCallbackManager",
    "AsyncCallbackManagerForChainGroup",
    "tracing_v2_enabled",
    "collect_runs",
    "atrace_as_chain_group",
    "trace_as_chain_group",
    "handle_event",
    "ahandle_event",
    "env_var_is_set",
    "Callbacks",
    "get_openai_callback",
    "wandb_tracing_enabled",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/callbacks/test_manager.py`

This file contains 36 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.callbacks.manager import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/callbacks/test_manager.py](../../../../../libs/langchain/tests/unit_tests/callbacks/test_manager.py)
- **Keyword Index**: [test_manager.py_kw.md](./test_manager.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

