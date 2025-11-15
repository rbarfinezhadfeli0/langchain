# Keywords: libs/partners/deepseek/tests/unit_tests/test_chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/deepseek/tests/unit_tests/test_chat_models.py`.

---

### Classs

#### `MockOpenAIResponse`

- **Type**: class
- **Description**: Mock OpenAI response model.
- **Line**: 20
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:20](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Methods**: `model_dump`

#### `SampleTool`

- **Type**: class
- **Description**: Sample tool schema for testing.
- **Line**: 248
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:248](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Methods**: 

#### `TestChatDeepSeekCustomUnit`

- **Type**: class
- **Description**: Custom tests specific to DeepSeek chat model.
- **Line**: 104
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:104](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Methods**: `test_create_chat_result_with_reasoning_content`, `test_create_chat_result_with_model_extra_reasoning`, `test_convert_chunk_with_reasoning_content`, `test_convert_chunk_with_reasoning`, `test_convert_chunk_without_reasoning`, `test_convert_chunk_with_empty_delta`, `test_get_request_payload`

#### `TestChatDeepSeekStrictMode`

- **Type**: class
- **Description**: Tests for DeepSeek strict mode support.

This tests the experimental beta feature that uses the beta API endpoint
when `strict=True` is used. These tests can be removed when strict mode
becomes stable
- **Line**: 254
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:254](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Methods**: `test_bind_tools_with_strict_mode_uses_beta_endpoint`, `test_bind_tools_without_strict_mode_uses_default_endpoint`, `test_with_structured_output_strict_mode_uses_beta_endpoint`

#### `TestChatDeepSeekUnit`

- **Type**: class
- **Description**: Standard unit tests for `ChatDeepSeek` chat model.
- **Line**: 66
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:66](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Methods**: `chat_model_class`, `init_from_env_params`, `chat_model_params`, `get_chat_model`

### Functions

#### `chat_model_class`

- **Type**: function
- **Description**: Chat model class being tested.
- **Line**: 70
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:70](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `chat_model_params`

- **Type**: function
- **Description**: Parameters to create chat model instance for testing.
- **Line**: 92
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:92](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `get_chat_model`

- **Type**: function
- **Description**: Get a chat model instance for testing.
- **Line**: 99
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:99](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `init_from_env_params`

- **Type**: function
- **Description**: Parameters to initialize from environment variables.
- **Line**: 75
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:75](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `model_dump`

- **Type**: function
- **Description**: Convert to dictionary, ensuring `reasoning_content` is included.
- **Line**: 26
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:26](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_bind_tools_with_strict_mode_uses_beta_endpoint`

- **Type**: function
- **Description**: Test that bind_tools with strict=True uses the beta endpoint.
- **Line**: 262
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:262](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_bind_tools_without_strict_mode_uses_default_endpoint`

- **Type**: function
- **Description**: Test bind_tools without strict or with strict=False uses default endpoint.
- **Line**: 280
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:280](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_convert_chunk_with_empty_delta`

- **Type**: function
- **Description**: Test that chunk with empty delta works correctly.
- **Line**: 216
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:216](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_convert_chunk_with_reasoning`

- **Type**: function
- **Description**: Test that reasoning is properly extracted from streaming chunk.
- **Line**: 174
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:174](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_convert_chunk_with_reasoning_content`

- **Type**: function
- **Description**: Test that reasoning_content is properly extracted from streaming chunk.
- **Line**: 147
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:147](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_convert_chunk_without_reasoning`

- **Type**: function
- **Description**: Test that chunk without reasoning fields works correctly.
- **Line**: 201
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:201](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_create_chat_result_with_model_extra_reasoning`

- **Type**: function
- **Description**: Test that reasoning is properly extracted from `model_extra`.
- **Line**: 125
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:125](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_create_chat_result_with_reasoning_content`

- **Type**: function
- **Description**: Test that reasoning_content is properly extracted from response.
- **Line**: 107
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:107](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_get_request_payload`

- **Type**: function
- **Description**: Test that tool message content is converted from list to string.
- **Line**: 231
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:231](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

#### `test_with_structured_output_strict_mode_uses_beta_endpoint`

- **Type**: function
- **Description**: Test that with_structured_output with strict=True uses beta endpoint.
- **Line**: 295
- **Reference**: [libs/partners/deepseek/tests/unit_tests/test_chat_models.py:295](../libs/partners/deepseek/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_deepseek.chat_models.ChatDeepSeek`

- **Type**: import
- **Description**: Imported module or function: langchain_deepseek.chat_models.ChatDeepSeek

#### `langchain_deepseek.chat_models.DEFAULT_API_BASE`

- **Type**: import
- **Description**: Imported module or function: langchain_deepseek.chat_models.DEFAULT_API_BASE

#### `langchain_tests.unit_tests.ChatModelUnitTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.unit_tests.ChatModelUnitTests

#### `openai.BaseModel`

- **Type**: import
- **Description**: Imported module or function: openai.BaseModel

#### `openai.types.chat.ChatCompletionMessage`

- **Type**: import
- **Description**: Imported module or function: openai.types.chat.ChatCompletionMessage

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

### Identifiers

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `ChatCompletionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `ChatDeepSeek`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `ChatModelUnitTests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `DeepSeek`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `MagicMock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Main`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `PYI051`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `PydanticBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Sample`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Standard`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Streaming`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `_convert_chunk_to_generation_chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `_create_chat_result`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `_get_request_payload`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `api_base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py

#### `becomes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/deepseek/tests/unit_tests/test_chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
