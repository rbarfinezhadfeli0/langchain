# Keywords: libs/langchain_v1/langchain/agents/middleware/todo.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/todo.py`.

---

### Classs

#### `PlanningState`

- **Type**: class
- **Description**: State schema for the todo middleware.
- **Line**: 37
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/todo.py:37](../libs/langchain_v1/langchain/agents/middleware/todo_docs.md)
- **Methods**: 

#### `Todo`

- **Type**: class
- **Description**: A single todo item with content and status.
- **Line**: 27
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/todo.py:27](../libs/langchain_v1/langchain/agents/middleware/todo_docs.md)
- **Methods**: 

#### `TodoListMiddleware`

- **Type**: class
- **Description**: Middleware that provides todo list management capabilities to agents.

This middleware adds a `write_todos` tool that allows agents to create and manage
structured task lists for complex multi-step op
- **Line**: 130
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/todo.py:130](../libs/langchain_v1/langchain/agents/middleware/todo_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the `TodoListMiddleware` with optional custom prompts.

Args:
    system_prompt: Custom system prompt to guide the agent on using the todo
        tool.
    tool_description: Custom descrip
- **Line**: 161
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/todo.py:161](../libs/langchain_v1/langchain/agents/middleware/todo_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.types.ModelCallResult`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelCallResult

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain.agents.middleware.types.OmitFromInput`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.OmitFromInput

#### `langchain.tools.InjectedToolCallId`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.InjectedToolCallId

### Identifiers

#### `After`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Array`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `BEFORE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Being`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Break`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Breakdown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Complete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Completion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Complex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Dynamically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `FULLY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Help`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `IMMEDIATELY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `IMPORTANT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Important`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `InjectedToolCallId`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Management`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Mark`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `ModelCallResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Never`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Notes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `ONLY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `OmitFromInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Planning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Quality`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Remember`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/todo.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
