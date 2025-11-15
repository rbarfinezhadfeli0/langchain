# Keywords: libs/core/langchain_core/callbacks/manager.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/callbacks/manager.py`.

---

### Classs

#### `AsyncCallbackManager`

- **Type**: class
- **Description**: Async callback manager that handles callbacks from LangChain.
- **Line**: 1779
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:1779](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `is_async`, `configure`

#### `AsyncCallbackManagerForChainGroup`

- **Type**: class
- **Description**: Async callback manager for the chain group.
- **Line**: 2168
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:2168](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `__init__`, `copy`, `merge`

#### `AsyncCallbackManagerForChainRun`

- **Type**: class
- **Description**: Async callback manager for chain run.
- **Line**: 949
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:949](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `get_sync`

#### `AsyncCallbackManagerForLLMRun`

- **Type**: class
- **Description**: Async callback manager for LLM run.
- **Line**: 756
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:756](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `get_sync`

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: class
- **Description**: Async callback manager for retriever run.
- **Line**: 1233
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:1233](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `get_sync`

#### `AsyncCallbackManagerForToolRun`

- **Type**: class
- **Description**: Async callback manager for tool run.
- **Line**: 1112
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:1112](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `get_sync`

#### `AsyncParentRunManager`

- **Type**: class
- **Description**: Async Parent Run Manager.
- **Line**: 654
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:654](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `get_child`

#### `AsyncRunManager`

- **Type**: class
- **Description**: Async Run Manager.
- **Line**: 592
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:592](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `get_sync`

#### `BaseRunManager`

- **Type**: class
- **Description**: Base class for run manager (a bound callback manager).
- **Line**: 461
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:461](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `__init__`, `get_noop_manager`

#### `CallbackManager`

- **Type**: class
- **Description**: Callback manager for LangChain.
- **Line**: 1308
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:1308](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `on_llm_start`, `on_chat_model_start`, `on_chain_start`, `on_tool_start`, `on_retriever_start`, `on_custom_event`, `configure`

#### `CallbackManagerForChainGroup`

- **Type**: class
- **Description**: Callback manager for the chain group.
- **Line**: 1647
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:1647](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `__init__`, `copy`, `merge`, `on_chain_end`, `on_chain_error`

#### `CallbackManagerForChainRun`

- **Type**: class
- **Description**: Callback manager for chain run.
- **Line**: 859
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:859](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `on_chain_end`, `on_chain_error`, `on_agent_action`, `on_agent_finish`

#### `CallbackManagerForLLMRun`

- **Type**: class
- **Description**: Callback manager for LLM run.
- **Line**: 676
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:676](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `on_llm_new_token`, `on_llm_end`, `on_llm_error`

#### `CallbackManagerForRetrieverRun`

- **Type**: class
- **Description**: Callback manager for retriever run.
- **Line**: 1179
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:1179](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `on_retriever_end`, `on_retriever_error`

#### `CallbackManagerForToolRun`

- **Type**: class
- **Description**: Callback manager for tool run.
- **Line**: 1058
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:1058](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `on_tool_end`, `on_tool_error`

#### `ParentRunManager`

- **Type**: class
- **Description**: Sync Parent Run Manager.
- **Line**: 570
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:570](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `get_child`

#### `RunManager`

- **Type**: class
- **Description**: Sync Run Manager.
- **Line**: 517
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:517](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Methods**: `on_text`, `on_retry`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the async callback manager.

Args:
    handlers: The list of handlers.
    inheritable_handlers: The list of inheritable handlers.
    parent_run_id: The ID of the parent run.
    parent_ru
- **Line**: 2171
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:2171](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Arguments**: `self`, `handlers`, `inheritable_handlers`, `parent_run_id`

#### `_configure`

- **Type**: function
- **Description**: Configure the callback manager.

Args:
    callback_manager_cls: The callback manager class.
    inheritable_callbacks: The inheritable callbacks.
    local_callbacks: The local callbacks.
    inherit
- **Line**: 2302
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:2302](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Arguments**: `callback_manager_cls`, `inheritable_callbacks`, `local_callbacks`, `inheritable_tags`, `local_tags`, `inheritable_metadata`, `local_metadata`

#### `_executor`

- **Type**: function
- **Description**: Function: _executor
- **Line**: 2672
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:2672](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Arguments**: 

#### `_get_debug`

- **Type**: function
- **Description**: Function: _get_debug
- **Line**: 59
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:59](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Arguments**: 

#### `_run_coros`

- **Type**: function
- **Description**: Function: _run_coros
- **Line**: 340
- **Reference**: [libs/core/langchain_core/callbacks/manager.py:340](../libs/core/langchain_core/callbacks/manager_docs.md)
- **Arguments**: `coros`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `atexit`

- **Type**: import
- **Description**: Imported module or function: atexit

### Identifiers

#### `ASYNC`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `AsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `AsyncGenerator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Capture`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `ChainManagerMixin`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Configure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `ConsoleCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Coroutine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `CustomCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Dispatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Free`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Func`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Group`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Ideally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `Keeps`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `LLMManagerMixin`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/manager.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
