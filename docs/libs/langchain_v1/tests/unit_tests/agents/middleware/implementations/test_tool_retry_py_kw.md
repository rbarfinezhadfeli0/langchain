# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py`.

---

### Classs

#### `CustomError`

- **Type**: class
- **Description**: Custom exception with retry_me attribute.
- **Line**: 479
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:479](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Methods**: `__init__`

#### `TemporaryFailureTool`

- **Type**: class
- **Description**: Tool that fails a certain number of times before succeeding.
- **Line**: 30
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:30](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Methods**: `__init__`, `__call__`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Execute the tool.

Args:
    input: Input string.

Returns:
    Success message if attempt >= fail_count.

Raises:
    ValueError: If attempt < fail_count.
- **Line**: 42
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:42](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Arguments**: `self`, `input`

#### `__init__`

- **Type**: function
- **Description**: Initialize custom error.

Args:
    message: Error message.
    retry_me: Whether this error should be retried.
- **Line**: 482
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:482](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Arguments**: `self`, `message`, `retry_me`

#### `custom_error_tool`

- **Type**: function
- **Description**: Tool that raises CustomError.
- **Line**: 495
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:495](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Arguments**: `input`

#### `custom_formatter`

- **Type**: function
- **Description**: Function: custom_formatter
- **Line**: 249
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:249](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Arguments**: `exc`

#### `failing_tool`

- **Type**: function
- **Description**: Tool that always fails.
- **Line**: 24
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:24](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Arguments**: `input`

#### `logging_middleware`

- **Type**: function
- **Description**: Function: logging_middleware
- **Line**: 861
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py:861](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry_docs.md)
- **Arguments**: `request`, `handler`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.tool_retry.ToolRetryMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.tool_retry.ToolRetryMiddleware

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

### Identifiers

#### `Allow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Constant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Delays`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `InMemorySaver`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Pass`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Retryable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Success`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Temporary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolCallRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewareadds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewareapplies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewareasync`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewarecaps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewarecomposes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewareinitialization`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewareonly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewareraises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewaresucceeds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `ToolRetryMiddlewarewith`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_retry.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
