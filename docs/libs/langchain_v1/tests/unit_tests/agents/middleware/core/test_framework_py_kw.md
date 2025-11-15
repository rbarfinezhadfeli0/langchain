# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py`.

---

### Classs

#### `AsyncMiddleware`

- **Type**: class
- **Description**: Class definition: AsyncMiddleware
- **Line**: 730
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:730](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: 

#### `AsyncMiddlewareOne`

- **Type**: class
- **Description**: Class definition: AsyncMiddlewareOne
- **Line**: 668
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:668](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: 

#### `AsyncMiddlewareTwo`

- **Type**: class
- **Description**: Class definition: AsyncMiddlewareTwo
- **Line**: 672
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:672](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: 

#### `AsyncOnlyMiddleware`

- **Type**: class
- **Description**: Class definition: AsyncOnlyMiddleware
- **Line**: 475
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:475](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: 

#### `CustomMiddleware`

- **Type**: class
- **Description**: Class definition: CustomMiddleware
- **Line**: 847
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:847](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `before_agent`, `after_agent`

#### `CustomState`

- **Type**: class
- **Description**: Class definition: CustomState
- **Line**: 344
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:344](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: 

#### `FakeModelWithBothToolCalls`

- **Type**: class
- **Description**: Class definition: FakeModelWithBothToolCalls
- **Line**: 282
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:282](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `__init__`

#### `MixedMiddleware`

- **Type**: class
- **Description**: Class definition: MixedMiddleware
- **Line**: 500
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:500](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `before_model`, `wrap_model_call`

#### `ModifyMiddleware`

- **Type**: class
- **Description**: Class definition: ModifyMiddleware
- **Line**: 243
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:243](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `wrap_model_call`

#### `MostlySyncMiddleware`

- **Type**: class
- **Description**: Class definition: MostlySyncMiddleware
- **Line**: 707
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:707](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `before_model`, `wrap_model_call`, `after_model`

#### `MyMiddleware`

- **Type**: class
- **Description**: Class definition: MyMiddleware
- **Line**: 457
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:457](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `before_model`, `after_model`

#### `NoopEight`

- **Type**: class
- **Description**: Class definition: NoopEight
- **Line**: 153
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:153](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `before_model`, `wrap_model_call`, `after_model`

#### `NoopOne`

- **Type**: class
- **Description**: Class definition: NoopOne
- **Line**: 222
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:222](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `after_agent`

#### `NoopSeven`

- **Type**: class
- **Description**: Class definition: NoopSeven
- **Line**: 138
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:138](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `before_model`, `wrap_model_call`, `after_model`

#### `NoopTwo`

- **Type**: class
- **Description**: Class definition: NoopTwo
- **Line**: 226
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:226](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `after_agent`

#### `NoopZero`

- **Type**: class
- **Description**: Class definition: NoopZero
- **Line**: 217
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:217](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `before_agent`

#### `TestAgentHooksCombined`

- **Type**: class
- **Description**: Test before_agent and after_agent hooks working together.
- **Line**: 872
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:872](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: `test_state_passthrough`, `test_multiple_middleware_instances`, `test_agent_hooks_run_once_with_multiple_model_calls`

#### `TestAgentMiddlewareHooks`

- **Type**: class
- **Description**: Test before_agent and after_agent middleware hooks.
- **Line**: 772
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:772](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: 

#### `WeatherResponse`

- **Type**: class
- **Description**: Weather response.
- **Line**: 270
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:270](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 283
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:283](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `self`

#### `after_agent`

- **Type**: function
- **Description**: Function: after_agent
- **Line**: 853
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:853](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `after_model`

- **Type**: function
- **Description**: Function: after_model
- **Line**: 727
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:727](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `after_one`

- **Type**: function
- **Description**: Function: after_one
- **Line**: 945
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:945](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `state`, `runtime`

#### `after_two`

- **Type**: function
- **Description**: Function: after_two
- **Line**: 949
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:949](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `state`, `runtime`

#### `before_agent`

- **Type**: function
- **Description**: Function: before_agent
- **Line**: 848
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:848](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_model`

- **Type**: function
- **Description**: Function: before_model
- **Line**: 708
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:708](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_one`

- **Type**: function
- **Description**: Function: before_one
- **Line**: 937
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:937](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `state`, `runtime`

#### `before_two`

- **Type**: function
- **Description**: Function: before_two
- **Line**: 941
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py:941](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework_docs.md)
- **Arguments**: `state`, `runtime`

### Imports

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.after_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.after_agent

#### `langchain.agents.middleware.after_model`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.after_model

#### `langchain.agents.middleware.before_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.before_agent

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `After`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `BaseCheckpointSaver`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Hook`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `InMemorySaver`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `InjectedState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `InjectedToolCallId`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `ModelCallResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `OmitFromInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `OmitFromOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Original`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `PrivateStateAttr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Regular`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `SnapshotAssertion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Sync`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py

#### `Temperature`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_framework.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
