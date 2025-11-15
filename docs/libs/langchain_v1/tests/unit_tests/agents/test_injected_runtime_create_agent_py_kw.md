# Keywords: libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py`.

---

### Classs

#### `CustomMiddleware`

- **Type**: class
- **Description**: Class definition: CustomMiddleware
- **Line**: 298
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:298](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Methods**: 

#### `CustomState`

- **Type**: class
- **Description**: Class definition: CustomState
- **Line**: 287
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:287](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Methods**: 

#### `TestMiddleware`

- **Type**: class
- **Description**: Class definition: TestMiddleware
- **Line**: 469
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:469](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Methods**: `before_model`, `after_model`

### Functions

#### `after_model`

- **Type**: function
- **Description**: Function: after_model
- **Line**: 474
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:474](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_model`

- **Type**: function
- **Description**: Function: before_model
- **Line**: 470
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:470](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `check_runtime_tool`

- **Type**: function
- **Description**: Tool that checks runtime availability.
- **Line**: 164
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:164](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Arguments**: `runtime`

#### `config_tool`

- **Type**: function
- **Description**: Tool that accesses config.
- **Line**: 247
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:247](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Arguments**: `x`, `runtime`

#### `custom_state_tool`

- **Type**: function
- **Description**: Tool that accesses custom state.
- **Line**: 293
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:293](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Arguments**: `x`, `runtime`

#### `error_tool`

- **Type**: function
- **Description**: Tool that may error.
- **Line**: 414
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py:414](../libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent_docs.md)
- **Arguments**: `x`, `runtime`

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

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langgraph.store.memory.InMemoryStore`

- **Type**: import
- **Description**: Imported module or function: langgraph.store.memory.InMemoryStore

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `BaseStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Count`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Even`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `HumanMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `InMemoryStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Processed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Regular`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Second`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Stored`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Tool1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Tool2`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `ToolRuntime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `Track`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_injected_runtime_create_agent.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
