# Documentation: libs/core/langchain_core/callbacks/__init__.py

## File Metadata
- **Path**: `libs/core/langchain_core/callbacks/__init__.py`
- **Type**: .py
- **Size**: 4225 bytes (4.13 KB)
- **Lines**: 133
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""**Callback handlers** allow listening to events in LangChain."""

from typing import TYPE_CHECKING

from langchain_core._import_utils import import_attr

if TYPE_CHECKING:
    from langchain_core.callbacks.base import (
        AsyncCallbackHandler,
        BaseCallbackHandler,
        BaseCallbackManager,
        CallbackManagerMixin,
        Callbacks,
        ChainManagerMixin,
        LLMManagerMixin,
        RetrieverManagerMixin,
        RunManagerMixin,
        ToolManagerMixin,
    )
    from langchain_core.callbacks.file import FileCallbackHandler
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
        adispatch_custom_event,
        dispatch_custom_event,
    )
    from langchain_core.callbacks.stdout import StdOutCallbackHandler
    from langchain_core.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
    from langchain_core.callbacks.usage import (
        UsageMetadataCallbackHandler,
        get_usage_metadata_callback,
    )

__all__ = (
    "AsyncCallbackHandler",
    "AsyncCallbackManager",
    "AsyncCallbackManagerForChainGroup",
    "AsyncCallbackManagerForChainRun",
    "AsyncCallbackManagerForLLMRun",
    "AsyncCallbackManagerForRetrieverRun",
    "AsyncCallbackManagerForToolRun",
    "AsyncParentRunManager",
    "AsyncRunManager",
    "BaseCallbackHandler",
    "BaseCallbackManager",
    "BaseRunManager",
    "CallbackManager",
    "CallbackManagerForChainGroup",
    "CallbackManagerForChainRun",
    "CallbackManagerForLLMRun",
    "CallbackManagerForRetrieverRun",
    "CallbackManagerForToolRun",
    "CallbackManagerMixin",
    "Callbacks",
    "ChainManagerMixin",
    "FileCallbackHandler",
    "LLMManagerMixin",
    "ParentRunManager",
    "RetrieverManagerMixin",
    "RunManager",
    "RunManagerMixin",
    "StdOutCallbackHandler",
    "StreamingStdOutCallbackHandler",
    "ToolManagerMixin",
    "UsageMetadataCallbackHandler",
    "adispatch_custom_event",
    "dispatch_custom_event",
    "get_usage_metadata_callback",
)

_dynamic_imports = {
    "AsyncCallbackHandler": "base",
    "BaseCallbackHandler": "base",
    "BaseCallbackManager": "base",
    "CallbackManagerMixin": "base",
    "Callbacks": "base",
    "ChainManagerMixin": "base",
    "LLMManagerMixin": "base",
    "RetrieverManagerMixin": "base",
    "RunManagerMixin": "base",
    "ToolManagerMixin": "base",
    "FileCallbackHandler": "file",
    "AsyncCallbackManager": "manager",
    "AsyncCallbackManagerForChainGroup": "manager",
    "AsyncCallbackManagerForChainRun": "manager",
    "AsyncCallbackManagerForLLMRun": "manager",
    "AsyncCallbackManagerForRetrieverRun": "manager",
    "AsyncCallbackManagerForToolRun": "manager",
    "AsyncParentRunManager": "manager",
    "AsyncRunManager": "manager",
    "BaseRunManager": "manager",
    "CallbackManager": "manager",
    "CallbackManagerForChainGroup": "manager",
    "CallbackManagerForChainRun": "manager",
    "CallbackManagerForLLMRun": "manager",
    "CallbackManagerForRetrieverRun": "manager",
    "CallbackManagerForToolRun": "manager",
    "ParentRunManager": "manager",
    "RunManager": "manager",
    "adispatch_custom_event": "manager",
    "dispatch_custom_event": "manager",
    "StdOutCallbackHandler": "stdout",
    "StreamingStdOutCallbackHandler": "streaming_stdout",
    "UsageMetadataCallbackHandler": "usage",
    "get_usage_metadata_callback": "usage",
}


def __getattr__(attr_name: str) -> object:
    module_name = _dynamic_imports.get(attr_name)
    result = import_attr(attr_name, module_name, __spec__.parent)
    globals()[attr_name] = result
    return result


def __dir__() -> list[str]:
    return list(__all__)

```

---

## High-Level Overview

**Module Description:**
**Callback handlers** allow listening to events in LangChain.

**Summary:**
- **Imports**: 36 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(attr_name)` (line 124)

#### `__dir__()` (line 131)

### Dependencies

**Imported modules:**
- `langchain_core._import_utils.import_attr`
- `langchain_core.callbacks.base.AsyncCallbackHandler`
- `langchain_core.callbacks.base.BaseCallbackHandler`
- `langchain_core.callbacks.base.BaseCallbackManager`
- `langchain_core.callbacks.base.CallbackManagerMixin`
- `langchain_core.callbacks.base.Callbacks`
- `langchain_core.callbacks.base.ChainManagerMixin`
- `langchain_core.callbacks.base.LLMManagerMixin`
- `langchain_core.callbacks.base.RetrieverManagerMixin`
- `langchain_core.callbacks.base.RunManagerMixin`
- `langchain_core.callbacks.base.ToolManagerMixin`
- `langchain_core.callbacks.file.FileCallbackHandler`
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
- `langchain_core.callbacks.manager.adispatch_custom_event`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/callbacks/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
