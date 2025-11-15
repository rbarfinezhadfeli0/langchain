# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py`.

---

### Classs

#### `AlwaysFailingModel`

- **Type**: class
- **Description**: Model that always fails.
- **Line**: 266
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:266](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Methods**: `__init__`, `_generate`, `_llm_type`

#### `AsyncAlwaysFailingModel`

- **Type**: class
- **Description**: Class definition: AsyncAlwaysFailingModel
- **Line**: 204
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:204](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Methods**: 

#### `AsyncFailingModel`

- **Type**: class
- **Description**: Class definition: AsyncFailingModel
- **Line**: 179
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:179](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Methods**: 

#### `AsyncFailingPrimaryModel`

- **Type**: class
- **Description**: Class definition: AsyncFailingPrimaryModel
- **Line**: 155
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:155](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Methods**: 

#### `FailingModel`

- **Type**: class
- **Description**: Model that always fails.
- **Line**: 226
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:226](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `FailingPrimaryModel`

- **Type**: class
- **Description**: Class definition: FailingPrimaryModel
- **Line**: 64
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:64](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Methods**: `_generate`

#### `SuccessModel`

- **Type**: class
- **Description**: Model that succeeds.
- **Line**: 236
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:236](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Methods**: `_generate`, `_llm_type`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 269
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:269](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: `self`, `name`

#### `_fake_runtime`

- **Type**: function
- **Description**: Function: _fake_runtime
- **Line**: 21
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:21](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 273
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:273](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: `self`, `messages`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 277
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:277](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: `self`

#### `_make_request`

- **Type**: function
- **Description**: Create a minimal ModelRequest for testing.
- **Line**: 25
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:25](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `mock_handler`

- **Type**: function
- **Description**: Function: mock_handler
- **Line**: 124
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:124](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: `req`

#### `test_all_models_fail`

- **Type**: function
- **Description**: Test that exception is raised when all models fail.
- **Line**: 110
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:110](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `test_fallback_on_primary_failure`

- **Type**: function
- **Description**: Test that fallback model is used when primary fails.
- **Line**: 61
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:61](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `test_model_fallback_middleware_exhausted_with_agent`

- **Type**: function
- **Description**: Test ModelFallbackMiddleware with agent.invoke when all models fail.
- **Line**: 263
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:263](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `test_model_fallback_middleware_initialization`

- **Type**: function
- **Description**: Test ModelFallbackMiddleware initialization.
- **Line**: 294
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:294](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `test_model_fallback_middleware_with_agent`

- **Type**: function
- **Description**: Test ModelFallbackMiddleware with agent.invoke and fallback models only.
- **Line**: 223
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:223](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `test_multiple_fallbacks`

- **Type**: function
- **Description**: Test that multiple fallback models are tried in sequence.
- **Line**: 85
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:85](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

#### `test_primary_model_succeeds`

- **Type**: function
- **Description**: Test that primary model is used when it succeeds.
- **Line**: 41
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py:41](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.model_fallback.ModelFallbackMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.model_fallback.ModelFallbackMiddleware

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain_core.language_models.chat_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.BaseChatModel

#### `langchain_core.language_models.fake_chat_models.GenericFakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.fake_chat_models.GenericFakeChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `model.FakeToolCallingModel`

- **Type**: import
- **Description**: Imported module or function: model.FakeToolCallingModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Fallback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `ModelFallbackMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Primary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Simulate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `_agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `awrap_model_call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `create_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `defined`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `fail`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py

#### `failing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_model_fallback.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
