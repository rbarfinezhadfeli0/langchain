# Keywords: libs/langchain_v1/langchain/agents/middleware/types.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/types.py`.

---

### Classs

#### `AgentMiddleware`

- **Type**: class
- **Description**: Base middleware class for an agent.

Subclass this and implement any of the defined methods to customize agent behavior
between steps in the main agent loop.
- **Line**: 205
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:205](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: `name`, `before_agent`, `before_model`, `after_model`, `wrap_model_call`, `after_agent`, `wrap_tool_call`

#### `AgentState`

- **Type**: class
- **Description**: State schema for the agent.
- **Line**: 179
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:179](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: 

#### `ModelRequest`

- **Type**: class
- **Description**: Model request information for the agent.
- **Line**: 84
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:84](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: `override`

#### `ModelResponse`

- **Type**: class
- **Description**: Response from model execution including messages and optional structured output.

The result will usually contain a single `AIMessage`, but may include an additional
`ToolMessage` if the model used a 
- **Line**: 133
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:133](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: 

#### `OmitFromSchema`

- **Type**: class
- **Description**: Annotation used to mark state attributes as omitted from input or output schemas.
- **Line**: 159
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:159](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: 

#### `_CallableReturningModelResponse`

- **Type**: class
- **Description**: Callable for model call interception with handler callback.

Receives handler callback to execute model and returns `ModelResponse` or
`AIMessage`.
- **Line**: 544
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:544](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: `__call__`

#### `_CallableReturningPromptString`

- **Type**: class
- **Description**: Callable that returns a prompt string given `ModelRequest` (contains state and runtime).
- **Line**: 536
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:536](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: `__call__`

#### `_CallableReturningToolResponse`

- **Type**: class
- **Description**: Callable for tool call interception with handler callback.

Receives handler callback to execute tool and returns final `ToolMessage` or
`Command`.
- **Line**: 560
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:560](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: `__call__`

#### `_CallableWithStateAndRuntime`

- **Type**: class
- **Description**: Callable with `AgentState` and `Runtime` as arguments.
- **Line**: 526
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:526](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: `__call__`

#### `_InputAgentState`

- **Type**: class
- **Description**: Input state schema for the agent.
- **Line**: 187
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:187](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: 

#### `_ModelRequestOverrides`

- **Type**: class
- **Description**: Possible overrides for `ModelRequest.override()` method.
- **Line**: 71
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:71](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: 

#### `_OutputAgentState`

- **Type**: class
- **Description**: Output state schema for the agent.
- **Line**: 193
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:193](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Methods**: 

### Functions

#### `__call__`

- **Type**: function
- **Description**: Intercept tool execution via handler callback.
- **Line**: 567
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:567](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Arguments**: `self`, `request`, `handler`

#### `after_agent`

- **Type**: function
- **Description**: Logic to run after the agent execution completes.
- **Line**: 383
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:383](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `after_model`

- **Type**: function
- **Description**: Logic to run after the model is called.
- **Line**: 242
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:242](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_agent`

- **Type**: function
- **Description**: Logic to run before the agent execution starts.
- **Line**: 226
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:226](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_model`

- **Type**: function
- **Description**: Logic to run before the model is called.
- **Line**: 234
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/types.py:234](../libs/langchain_v1/langchain/agents/middleware/types_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `ARG001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `About`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `AfterAgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `AfterModelMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Asynchronous`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `BeforeAgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `BeforeModelMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `CallableT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Conditional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `ContextT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Converts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Delegate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Destination`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `DynamicPromptMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `EphemeralValue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/types.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
