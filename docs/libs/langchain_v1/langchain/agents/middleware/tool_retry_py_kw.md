# Keywords: libs/langchain_v1/langchain/agents/middleware/tool_retry.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/tool_retry.py`.

---

### Classs

#### `ToolRetryMiddleware`

- **Type**: class
- **Description**: Middleware that automatically retries failed tool calls with configurable backoff.

Supports retrying on specific exceptions and exponential backoff.

Examples:
    Basic usage with default settings (
- **Line**: 23
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_retry.py:23](../libs/langchain_v1/langchain/agents/middleware/tool_retry_docs.md)
- **Methods**: `__init__`, `_should_retry_tool`, `_should_retry_exception`, `_calculate_delay`, `_format_failure_message`, `_handle_failure`, `wrap_tool_call`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize `ToolRetryMiddleware`.

Args:
    max_retries: Maximum number of retry attempts after the initial call.
        Default is `2` retries (`3` total attempts). Must be `>= 0`.
    tools: Optio
- **Line**: 121
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_retry.py:121](../libs/langchain_v1/langchain/agents/middleware/tool_retry_docs.md)
- **Arguments**: `self`

#### `_calculate_delay`

- **Type**: function
- **Description**: Calculate delay for the given retry attempt.

Args:
    retry_number: The retry attempt number (0-indexed).

Returns:
    Delay in seconds before next retry.
- **Line**: 231
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_retry.py:231](../libs/langchain_v1/langchain/agents/middleware/tool_retry_docs.md)
- **Arguments**: `self`, `retry_number`

#### `_format_failure_message`

- **Type**: function
- **Description**: Format the failure message when retries are exhausted.

Args:
    tool_name: Name of the tool that failed.
    exc: The exception that caused the failure.
    attempts_made: Number of attempts actuall
- **Line**: 256
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_retry.py:256](../libs/langchain_v1/langchain/agents/middleware/tool_retry_docs.md)
- **Arguments**: `self`, `tool_name`, `exc`, `attempts_made`

#### `_handle_failure`

- **Type**: function
- **Description**: Handle failure when all retries are exhausted.

Args:
    tool_name: Name of the tool that failed.
    tool_call_id: ID of the tool call (may be `None`).
    exc: The exception that caused the failure
- **Line**: 271
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_retry.py:271](../libs/langchain_v1/langchain/agents/middleware/tool_retry_docs.md)
- **Arguments**: `self`, `tool_name`, `tool_call_id`, `exc`, `attempts_made`

#### `_should_retry_exception`

- **Type**: function
- **Description**: Check if the exception should trigger a retry.

Args:
    exc: The exception that occurred.

Returns:
    `True` if the exception should be retried, `False` otherwise.
- **Line**: 218
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_retry.py:218](../libs/langchain_v1/langchain/agents/middleware/tool_retry_docs.md)
- **Arguments**: `self`, `exc`

#### `_should_retry_tool`

- **Type**: function
- **Description**: Check if retry logic should apply to this tool.

Args:
    tool_name: Name of the tool being called.

Returns:
    `True` if retry logic should apply, `False` otherwise.
- **Line**: 205
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_retry.py:205](../libs/langchain_v1/langchain/agents/middleware/tool_retry_docs.md)
- **Arguments**: `self`, `tool_name`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.ToolCallRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ToolCallRequest

#### `langchain.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.BaseTool

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.types.Command`

- **Type**: import
- **Description**: Imported module or function: langgraph.types.Command

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `BLE001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Caps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Constant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Continue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Database`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Delay`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Formatted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `HTTPError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Initial`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Intercept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Multiplier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Pass`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_retry.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
