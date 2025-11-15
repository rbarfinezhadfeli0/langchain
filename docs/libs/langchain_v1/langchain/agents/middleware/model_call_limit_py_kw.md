# Keywords: libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/model_call_limit.py`.

---

### Classs

#### `ModelCallLimitExceededError`

- **Type**: class
- **Description**: Exception raised when model call limits are exceeded.

This exception is raised when the configured exit behavior is `'error'` and either
the thread or run model call limit has been exceeded.
- **Line**: 58
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/model_call_limit.py:58](../libs/langchain_v1/langchain/agents/middleware/model_call_limit_docs.md)
- **Methods**: `__init__`

#### `ModelCallLimitMiddleware`

- **Type**: class
- **Description**: Tracks model call counts and enforces limits.

This middleware monitors the number of model calls made during agent execution
and can terminate the agent when specified limits are reached. It supports
- **Line**: 89
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/model_call_limit.py:89](../libs/langchain_v1/langchain/agents/middleware/model_call_limit_docs.md)
- **Methods**: `__init__`, `before_model`, `after_model`

#### `ModelCallLimitState`

- **Type**: class
- **Description**: State schema for `ModelCallLimitMiddleware`.

Extends `AgentState` with model call tracking fields.
- **Line**: 22
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/model_call_limit.py:22](../libs/langchain_v1/langchain/agents/middleware/model_call_limit_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the call tracking middleware.

Args:
    thread_limit: Maximum number of model calls allowed per thread.

        `None` means no limit.
    run_limit: Maximum number of model calls allowed
- **Line**: 119
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/model_call_limit.py:119](../libs/langchain_v1/langchain/agents/middleware/model_call_limit_docs.md)
- **Arguments**: `self`

#### `_build_limit_exceeded_message`

- **Type**: function
- **Description**: Build a message indicating which limits were exceeded.

Args:
    thread_count: Current thread model call count.
    run_count: Current run model call count.
    thread_limit: Thread model call limit 
- **Line**: 32
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/model_call_limit.py:32](../libs/langchain_v1/langchain/agents/middleware/model_call_limit_docs.md)
- **Arguments**: `thread_count`, `run_count`, `thread_limit`, `run_limit`

#### `after_model`

- **Type**: function
- **Description**: Increment model call counts after a model call.

Args:
    state: The current agent state.
    runtime: The langgraph runtime.

Returns:
    State updates with incremented call counts.
- **Line**: 224
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/model_call_limit.py:224](../libs/langchain_v1/langchain/agents/middleware/model_call_limit_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_model`

- **Type**: function
- **Description**: Check model call limits before making a model call.

Args:
    state: The current agent state containing call counts.
    runtime: The langgraph runtime.

Returns:
    If limits are exceeded and exit_
- **Line**: 159
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/model_call_limit.py:159](../libs/langchain_v1/langchain/agents/middleware/model_call_limit_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.types.PrivateStateAttr`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.PrivateStateAttr

#### `langchain.agents.middleware.types.hook_config`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.hook_config

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langgraph.channels.untracked_value.UntrackedValue`

- **Type**: import
- **Description**: Imported module or function: langgraph.channels.untracked_value.UntrackedValue

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `typing.Annotated`

- **Type**: import
- **Description**: Imported module or function: typing.Annotated

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing_extensions.NotRequired`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.NotRequired

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Extends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Help`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Increment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Jump`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `PrivateStateAttr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `State`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Thread`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `Tracks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `UntrackedValue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `aafter_model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `abefore_model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/model_call_limit.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
