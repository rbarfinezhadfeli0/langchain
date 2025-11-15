# Keywords: libs/langchain_v1/langchain/agents/factory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/factory.py`.

---

### Functions

#### `_add_middleware_edge`

- **Type**: function
- **Description**: Add an edge to the graph for a middleware node.

Args:
    graph: The graph to add the edge to.
    name: The name of the middleware node.
    default_destination: The default destination for the edge
- **Line**: 1623
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:1623](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `graph`

#### `_chain_async_model_call_handlers`

- **Type**: function
- **Description**: Compose multiple async `wrap_model_call` handlers into single middleware stack.

Args:
    handlers: List of async handlers. First handler wraps all others.

Returns:
    Composed async handler, or `N
- **Line**: 198
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:198](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `handlers`

#### `_chain_async_tool_call_wrappers`

- **Type**: function
- **Description**: Compose async wrappers into middleware stack (first = outermost).

Args:
    wrappers: Async wrappers in middleware order.

Returns:
    Composed async wrapper, or `None` if empty.
- **Line**: 480
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:480](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `wrappers`

#### `_chain_model_call_handlers`

- **Type**: function
- **Description**: Compose multiple wrap_model_call handlers into single middleware stack.

Composes handlers so first in list becomes outermost layer. Each handler
receives a handler callback to execute inner layers.


- **Line**: 86
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:86](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `handlers`

#### `_chain_tool_call_wrappers`

- **Type**: function
- **Description**: Compose wrappers into middleware stack (first = outermost).

Args:
    wrappers: Wrappers in middleware order.

Returns:
    Composed wrapper, or `None` if empty.

Example:
    wrapper = _chain_tool_c
- **Line**: 434
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:434](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `wrappers`

#### `_execute_model_sync`

- **Type**: function
- **Description**: Execute model and return response.

This is the core model execution logic wrapped by `wrap_model_call` handlers.
Raises any exceptions that occur during model invocation.
- **Line**: 1085
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:1085](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `request`

#### `_extract_metadata`

- **Type**: function
- **Description**: Extract metadata from a field type, handling Required/NotRequired and Annotated wrappers.
- **Line**: 314
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:314](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `type_`

#### `_fetch_last_ai_and_tool_messages`

- **Type**: function
- **Description**: Function: _fetch_last_ai_and_tool_messages
- **Line**: 1492
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:1492](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `messages`

#### `_get_bound_model`

- **Type**: function
- **Description**: Get the model with appropriate tool bindings.

Performs auto-detection of strategy if needed based on model capabilities.

Args:
    request: The model request containing model, tools, and response fo
- **Line**: 971
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:971](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `request`

#### `_get_can_jump_to`

- **Type**: function
- **Description**: Get the `can_jump_to` list from either sync or async hook methods.

Args:
    middleware: The middleware instance to inspect.
    hook_name: The name of the hook (`'before_model'` or `'after_model'`).
- **Line**: 329
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:329](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `middleware`, `hook_name`

#### `_handle_model_output`

- **Type**: function
- **Description**: Handle model output including structured responses.

Args:
    output: The AI message output from the model.
    effective_response_format: The actual strategy used
        (may differ from initial if
- **Line**: 866
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:866](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `output`, `effective_response_format`

#### `_handle_structured_output_error`

- **Type**: function
- **Description**: Handle structured output error. Returns `(should_retry, retry_tool_message)`.
- **Line**: 404
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:404](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `exception`, `response_format`

#### `_make_model_to_model_edge`

- **Type**: function
- **Description**: Function: _make_model_to_model_edge
- **Line**: 1564
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:1564](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: 

#### `_make_model_to_tools_edge`

- **Type**: function
- **Description**: Function: _make_model_to_tools_edge
- **Line**: 1508
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:1508](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: 

#### `_make_tools_to_model_edge`

- **Type**: function
- **Description**: Function: _make_tools_to_model_edge
- **Line**: 1591
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:1591](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: 

#### `_normalize_to_model_response`

- **Type**: function
- **Description**: Normalize middleware return value to ModelResponse.
- **Line**: 79
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:79](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `result`

#### `_resolve_jump`

- **Type**: function
- **Description**: Function: _resolve_jump
- **Line**: 1477
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:1477](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `jump_to`

#### `_resolve_schema`

- **Type**: function
- **Description**: Resolve schema by merging schemas and optionally respecting `OmitFromSchema` annotations.

Args:
    schemas: List of schema types to merge
    schema_name: Name for the generated `TypedDict`
    omit
- **Line**: 283
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:283](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `schemas`, `schema_name`, `omit_flag`

#### `_supports_provider_strategy`

- **Type**: function
- **Description**: Check if a model supports provider-specific structured output.

Args:
    model: Model name string or `BaseChatModel` instance.
    tools: Optional list of tools provided to the agent. Needed because 
- **Line**: 364
- **Reference**: [libs/langchain_v1/langchain/agents/factory.py:364](../libs/langchain_v1/langchain/agents/factory_docs.md)
- **Arguments**: `model`, `tools`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `AutoStrategy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `BLE001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Backward`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `BaseCache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `BaseStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Built`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `CLIENT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Checkpointer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `CompiledStateGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Compose`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Composed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Composes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Compute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Connect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Connection`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `ContextT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Continue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/factory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
