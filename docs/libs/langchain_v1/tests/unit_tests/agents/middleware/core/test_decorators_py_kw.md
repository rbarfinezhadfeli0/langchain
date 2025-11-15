# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py`.

---

### Classs

#### `AsyncOnlyMiddleware`

- **Type**: class
- **Description**: Class definition: AsyncOnlyMiddleware
- **Line**: 499
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:499](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Methods**: 

#### `CustomState`

- **Type**: class
- **Description**: Custom state schema for testing.
- **Line**: 28
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:28](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Methods**: 

#### `EmptyMiddleware`

- **Type**: class
- **Description**: Class definition: EmptyMiddleware
- **Line**: 472
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:472](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Methods**: 

#### `JumpMiddleware`

- **Type**: class
- **Description**: Class definition: JumpMiddleware
- **Line**: 173
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:173](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Methods**: `before_model`, `after_model`

#### `SyncOnlyMiddleware`

- **Type**: class
- **Description**: Class definition: SyncOnlyMiddleware
- **Line**: 487
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:487](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Methods**: `before_model`

### Functions

#### `after_model`

- **Type**: function
- **Description**: Function: after_model
- **Line**: 181
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:181](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_model`

- **Type**: function
- **Description**: Function: before_model
- **Line**: 489
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:489](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `conditional_after`

- **Type**: function
- **Description**: Function: conditional_after
- **Line**: 207
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:207](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `state`, `runtime`

#### `conditional_before`

- **Type**: function
- **Description**: Function: conditional_before
- **Line**: 193
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:193](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `state`, `runtime`

#### `context_aware_prompt`

- **Type**: function
- **Description**: Function: context_aware_prompt
- **Line**: 637
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:637](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `request`

#### `custom_after_model`

- **Type**: function
- **Description**: Function: custom_after_model
- **Line**: 68
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:68](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `state`, `runtime`

#### `custom_before_model`

- **Type**: function
- **Description**: Function: custom_before_model
- **Line**: 46
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:46](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `state`, `runtime`

#### `custom_on_model_call`

- **Type**: function
- **Description**: Function: custom_on_model_call
- **Line**: 92
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:92](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `request`, `handler`

#### `custom_prompt`

- **Type**: function
- **Description**: Function: custom_prompt
- **Line**: 608
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:608](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `request`

#### `early_exit`

- **Type**: function
- **Description**: Function: early_exit
- **Line**: 225
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:225](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `state`, `runtime`

#### `first_prompt`

- **Type**: function
- **Description**: Function: first_prompt
- **Line**: 705
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py:705](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators_docs.md)
- **Arguments**: `request`

### Imports

#### `langchain.agents.factory._get_can_jump_to`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory._get_can_jump_to

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.after_model`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.after_model

#### `langchain.agents.middleware.types.before_model`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.before_model

#### `langchain.agents.middleware.types.dynamic_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.dynamic_prompt

#### `langchain.agents.middleware.types.hook_config`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.hook_config

#### `langchain.agents.middleware.types.wrap_model_call`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.wrap_model_call

#### `langchain.agents.middleware.types.wrap_tool_call`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.wrap_tool_call

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `langgraph.types.Command`

- **Type**: import
- **Description**: Imported module or function: langgraph.types.Command

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `AsyncAfterModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `AsyncBeforeModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `AsyncOnModelCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Consolidated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `CustomAfterModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `CustomBeforeModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `CustomOnModelCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Dynamic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Handled`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Mixed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `MixedBeforeModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `MixedOnModelCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Modified`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Original`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Overridden`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Second`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `SnapshotAssertion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Sync`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `World`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `__can_jump_to__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py

#### `_get_can_jump_to`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_decorators.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
