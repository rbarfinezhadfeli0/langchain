# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py`.

---

### Functions

#### `access_runtime`

- **Type**: function
- **Description**: Function: access_runtime
- **Line**: 184
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:184](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `access_state`

- **Type**: function
- **Description**: Function: access_state
- **Line**: 148
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:148](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `calculator`

- **Type**: function
- **Description**: Calculate an expression.
- **Line**: 27
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:27](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `expression`

#### `extra_tool`

- **Type**: function
- **Description**: Extra tool registered with middleware.
- **Line**: 453
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:453](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `input`

#### `failing_tool`

- **Type**: function
- **Description**: Tool that always fails.
- **Line**: 33
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:33](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `input`

#### `first_passthrough`

- **Type**: function
- **Description**: Function: first_passthrough
- **Line**: 640
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:640](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `inner`

- **Type**: function
- **Description**: Function: inner
- **Line**: 541
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:541](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `inner_middleware`

- **Type**: function
- **Description**: Function: inner_middleware
- **Line**: 366
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:366](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `inner_short_circuit`

- **Type**: function
- **Description**: Function: inner_short_circuit
- **Line**: 599
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:599](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `intercepting_outer`

- **Type**: function
- **Description**: Function: intercepting_outer
- **Line**: 528
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:528](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `log_tool_calls`

- **Type**: function
- **Description**: Function: log_tool_calls
- **Line**: 403
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:403](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `logging_middleware`

- **Type**: function
- **Description**: Function: logging_middleware
- **Line**: 79
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:79](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `middle`

- **Type**: function
- **Description**: Function: middle
- **Line**: 477
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:477](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `modify_args`

- **Type**: function
- **Description**: Function: modify_args
- **Line**: 113
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:113](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `modify_response`

- **Type**: function
- **Description**: Function: modify_response
- **Line**: 317
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:317](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `monitor_execution`

- **Type**: function
- **Description**: Function: monitor_execution
- **Line**: 769
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:769](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

#### `my_custom_wrapper`

- **Type**: function
- **Description**: Function: my_custom_wrapper
- **Line**: 702
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py:702](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call_docs.md)
- **Arguments**: `request`, `handler`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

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

#### `langgraph.types.Command`

- **Type**: import
- **Description**: Imported module or function: langgraph.types.Command

### Identifiers

#### `Access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Calculated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Continue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `CustomToolWrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `FirstPassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Handler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `InMemorySaver`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `InnerShortCircuit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `InnerWrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `InterceptingOuter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `MODIFIED`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Metrics`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `MiddleWrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Modify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Outer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `OuterWrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Results`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Same`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `SecondIntercepting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `ThirdPassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `ToolCallRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_tool_call.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
