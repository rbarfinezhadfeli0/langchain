# Keywords: libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py`.

---

### Classs

#### `FakeToolCallingModel`

- **Type**: class
- **Description**: Fake model for testing middleware.
- **Line**: 22
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py:22](../libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching_docs.md)
- **Methods**: `_generate`, `_llm_type`

### Functions

#### `_generate`

- **Type**: function
- **Description**: Top Level call
- **Line**: 25
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py:25](../libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 50
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py:50](../libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching_docs.md)
- **Arguments**: `self`

#### `mock_handler`

- **Type**: function
- **Description**: Function: mock_handler
- **Line**: 111
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py:111](../libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching_docs.md)
- **Arguments**: `req`

#### `test_anthropic_prompt_caching_middleware_initialization`

- **Type**: function
- **Description**: Test AnthropicPromptCachingMiddleware initialization.
- **Line**: 54
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py:54](../libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching_docs.md)
- **Arguments**: 

#### `test_anthropic_prompt_caching_middleware_unsupported_model`

- **Type**: function
- **Description**: Test AnthropicPromptCachingMiddleware with unsupported model.
- **Line**: 95
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py:95](../libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching_docs.md)
- **Arguments**: 

### Imports

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain_anthropic.chat_models.ChatAnthropic`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.chat_models.ChatAnthropic

#### `langchain_anthropic.middleware.AnthropicPromptCachingMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.AnthropicPromptCachingMiddleware

#### `langchain_core.callbacks.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.language_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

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

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `unittest.mock.MagicMock`

- **Type**: import
- **Description**: Imported module or function: unittest.mock.MagicMock

#### `warnings`

- **Type**: import
- **Description**: Imported module or function: warnings

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `AnthropicPromptCachingMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Cache`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Level`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `MagicMock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Since`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Single`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `World`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `_agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `added`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `awrap_model_call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `cache_control`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `caching`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `catch_warnings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_prompt_caching.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
