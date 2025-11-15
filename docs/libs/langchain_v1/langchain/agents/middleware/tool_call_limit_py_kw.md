# Keywords: libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py`.

---

### Classs

#### `ToolCallLimitExceededError`

- **Type**: class
- **Description**: Exception raised when tool call limits are exceeded.

This exception is raised when the configured exit behavior is `'error'` and either
the thread or run tool call limit has been exceeded.
- **Line**: 101
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:101](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Methods**: `__init__`

#### `ToolCallLimitMiddleware`

- **Type**: class
- **Description**: Track tool call counts and enforces limits during agent execution.

This middleware monitors the number of tool calls made and can terminate or
restrict execution when limits are exceeded. It supports
- **Line**: 137
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:137](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Methods**: `__init__`, `name`, `_would_exceed_limit`, `_matches_tool_filter`, `_separate_tool_calls`, `after_model`

#### `ToolCallLimitState`

- **Type**: class
- **Description**: State schema for `ToolCallLimitMiddleware`.

Extends `AgentState` with tool call tracking fields.

The count fields are dictionaries mapping tool names to execution counts. This
allows multiple middle
- **Line**: 35
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:35](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the tool call limit middleware.

Args:
    tool_name: Name of the specific tool to limit. If `None`, limits apply
        to all tools.
    thread_limit: Maximum number of tool calls allowe
- **Line**: 193
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:193](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Arguments**: `self`

#### `_build_final_ai_message_content`

- **Type**: function
- **Description**: Build the final AI message content for `'end'` behavior.

This message is displayed to the user, so it should include detailed information
about which limits were exceeded.

Args:
    thread_count: Cu
- **Line**: 67
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:67](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Arguments**: `thread_count`, `run_count`, `thread_limit`, `run_limit`, `tool_name`

#### `_build_tool_message_content`

- **Type**: function
- **Description**: Build the error message content for `ToolMessage` when limit is exceeded.

This message is sent to the model, so it should not reference thread/run concepts
that the model has no notion of.

Args:
   
- **Line**: 49
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:49](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Arguments**: `tool_name`

#### `_matches_tool_filter`

- **Type**: function
- **Description**: Check if a tool call matches this middleware's tool filter.

Args:
    tool_call: The tool call to check.

Returns:
    True if this middleware should track this tool call.
- **Line**: 272
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:272](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Arguments**: `self`, `tool_call`

#### `_separate_tool_calls`

- **Type**: function
- **Description**: Separate tool calls into allowed and blocked based on limits.

Args:
    tool_calls: List of tool calls to evaluate.
    thread_count: Current thread call count.
    run_count: Current run call count.
- **Line**: 283
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:283](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Arguments**: `self`, `tool_calls`, `thread_count`, `run_count`

#### `_would_exceed_limit`

- **Type**: function
- **Description**: Check if incrementing the counts would exceed any configured limit.

Args:
    thread_count: Current thread call count.
    run_count: Current run call count.

Returns:
    True if either limit would 
- **Line**: 258
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:258](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Arguments**: `self`, `thread_count`, `run_count`

#### `after_model`

- **Type**: function
- **Description**: Increment tool call counts after a model call and check limits.

Args:
    state: The current agent state.
    runtime: The langgraph runtime.

Returns:
    State updates with incremented tool call co
- **Line**: 316
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py:316](../libs/langchain_v1/langchain/agents/middleware/tool_call_limit_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Block`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `ContextT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Continue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `ExitBehavior`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Extends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Includes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Increment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Inject`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `PrivateStateAttr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `ResponseT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Separate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `State`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Stop`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py

#### `Strict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
