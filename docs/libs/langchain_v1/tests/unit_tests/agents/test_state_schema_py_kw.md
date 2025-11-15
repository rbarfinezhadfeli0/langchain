# Keywords: libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py`.

---

### Classs

#### `AsyncState`

- **Type**: class
- **Description**: Class definition: AsyncState
- **Line**: 167
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:167](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Methods**: 

#### `CustomState`

- **Type**: class
- **Description**: Class definition: CustomState
- **Line**: 52
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:52](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Methods**: 

#### `ExtendedState`

- **Type**: class
- **Description**: Class definition: ExtendedState
- **Line**: 83
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:83](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Methods**: 

#### `MiddlewareState`

- **Type**: class
- **Description**: Class definition: MiddlewareState
- **Line**: 114
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:114](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Methods**: 

#### `TestMiddleware`

- **Type**: class
- **Description**: Class definition: TestMiddleware
- **Line**: 119
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:119](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Methods**: `before_model`

#### `UserState`

- **Type**: class
- **Description**: Class definition: UserState
- **Line**: 111
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:111](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Methods**: 

### Functions

#### `before_model`

- **Type**: function
- **Description**: Function: before_model
- **Line**: 122
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:122](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `counter_tool`

- **Type**: function
- **Description**: Tool that accesses custom state field.
- **Line**: 89
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:89](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: `x`, `runtime`

#### `simple_tool`

- **Type**: function
- **Description**: Simple tool for basic tests.
- **Line**: 24
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:24](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: `x`

#### `test_state_schema_multiple_custom_fields`

- **Type**: function
- **Description**: Test that multiple custom state fields are preserved through agent execution.
- **Line**: 49
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:49](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: 

#### `test_state_schema_none_uses_default`

- **Type**: function
- **Description**: Test that state_schema=None uses default AgentState.
- **Line**: 148
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:148](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: 

#### `test_state_schema_single_custom_field`

- **Type**: function
- **Description**: Test that a single custom state field is preserved through agent execution.
- **Line**: 29
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:29](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: 

#### `test_state_schema_with_middleware`

- **Type**: function
- **Description**: Test that state_schema merges with middleware state schemas.
- **Line**: 108
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:108](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: 

#### `test_state_schema_with_tool_runtime`

- **Type**: function
- **Description**: Test that custom state fields are accessible via ToolRuntime.
- **Line**: 80
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py:80](../libs/langchain_v1/tests/unit_tests/agents/test_state_schema_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain.agents.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.create_agent

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.tools.ToolRuntime`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.ToolRuntime

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `model.FakeToolCallingModel`

- **Type**: import
- **Description**: Imported module or function: model.FakeToolCallingModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `Alice`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `Counter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `Simple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `ToolRuntime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `accesses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `accessible`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `async_field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `async_tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `async_value`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `call_1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `counter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `create_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `custom_field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `execution`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `extend`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `fields`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_state_schema.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
