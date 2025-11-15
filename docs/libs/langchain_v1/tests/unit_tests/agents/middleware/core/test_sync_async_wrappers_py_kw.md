# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py`.

---

### Classs

#### `AsyncOnlyMiddleware`

- **Type**: class
- **Description**: Class definition: AsyncOnlyMiddleware
- **Line**: 280
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:280](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Methods**: 

#### `BothSyncAsyncMiddleware`

- **Type**: class
- **Description**: Class definition: BothSyncAsyncMiddleware
- **Line**: 198
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:198](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Methods**: `wrap_tool_call`

#### `SyncOnlyMiddleware`

- **Type**: class
- **Description**: Class definition: SyncOnlyMiddleware
- **Line**: 274
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:274](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Methods**: `wrap_tool_call`

#### `TestSyncAsyncMiddlewareComposition`

- **Type**: class
- **Description**: Test sync/async middleware composition behavior.
- **Line**: 32
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:32](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Methods**: `test_sync_only_middleware_works_on_sync_path`, `test_async_only_middleware_raises_on_sync_path`, `test_both_sync_and_async_middleware_uses_appropriate_path`, `test_mixed_middleware_composition_sync_path_with_async_only_fails`, `test_decorator_sync_only_works_both_paths`, `test_decorator_async_only_raises_on_sync_path`

### Functions

#### `calculator`

- **Type**: function
- **Description**: Calculate an expression.
- **Line**: 27
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:27](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `expression`

#### `my_wrapper`

- **Type**: function
- **Description**: Function: my_wrapper
- **Line**: 347
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:347](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `request`, `handler`

#### `search`

- **Type**: function
- **Description**: Search for information.
- **Line**: 21
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:21](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `query`

#### `test_async_only_middleware_raises_on_sync_path`

- **Type**: function
- **Description**: Middleware with only async awrap_tool_call raises NotImplementedError on sync path.
- **Line**: 129
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:129](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `self`

#### `test_both_sync_and_async_middleware_uses_appropriate_path`

- **Type**: function
- **Description**: Middleware with both sync and async uses correct implementation per path.
- **Line**: 156
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:156](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `self`

#### `test_decorator_async_only_raises_on_sync_path`

- **Type**: function
- **Description**: Decorator-created async-only middleware raises on sync path.
- **Line**: 402
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:402](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `self`

#### `test_decorator_sync_only_works_both_paths`

- **Type**: function
- **Description**: Decorator-created sync-only middleware works on both paths.
- **Line**: 310
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:310](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `self`

#### `test_mixed_middleware_composition_sync_path_with_async_only_fails`

- **Type**: function
- **Description**: Multiple middleware on sync path fails if any are async-only.
- **Line**: 271
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:271](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `self`

#### `test_sync_only_middleware_works_on_sync_path`

- **Type**: function
- **Description**: Middleware with only sync wrap_tool_call works on sync path.
- **Line**: 35
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:35](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `self`

#### `wrap_tool_call`

- **Type**: function
- **Description**: Function: wrap_tool_call
- **Line**: 277
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py:277](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers_docs.md)
- **Arguments**: `self`, `request`, `handler`

### Imports

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.ToolCallRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ToolCallRequest

#### `langchain.agents.middleware.types.wrap_tool_call`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.wrap_tool_call

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langgraph.checkpoint.memory.InMemorySaver`

- **Type**: import
- **Description**: Imported module or function: langgraph.checkpoint.memory.InMemorySaver

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.agents.model.FakeToolCallingModel`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.agents.model.FakeToolCallingModel

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `AsyncOnly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Calculated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `InMemorySaver`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Results`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Sync`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `SyncOnly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `ToolCallRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `async_called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `awrap_tool_call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `call_log`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `checkpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `checkpointer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `composition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `configurable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `correct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `create_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py

#### `created`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_sync_async_wrappers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
