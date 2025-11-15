# Keywords: libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py`.

---

### Classs

#### `AudioModelTests`

- **Type**: class
- **Description**: Class definition: AudioModelTests
- **Line**: 137
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:137](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Methods**: `chat_model_class`, `chat_model_params`, `supports_audio_inputs`

#### `TestOpenAIStandard`

- **Type**: class
- **Description**: Class definition: TestOpenAIStandard
- **Line**: 18
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:18](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Methods**: `chat_model_class`, `chat_model_params`, `supports_image_inputs`, `supports_image_urls`, `supports_json_mode`, `supports_anthropic_inputs`, `supported_usage_metadata_details`, `enable_vcr_tests`, `invoke_with_cache_read_input`, `invoke_with_reasoning_output`

### Functions

#### `_invoke`

- **Type**: function
- **Description**: Function: _invoke
- **Line**: 126
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:126](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `llm`, `input_`, `stream`

#### `chat_model_class`

- **Type**: function
- **Description**: Function: chat_model_class
- **Line**: 139
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:139](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `chat_model_params`

- **Type**: function
- **Description**: Function: chat_model_params
- **Line**: 143
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:143](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `enable_vcr_tests`

- **Type**: function
- **Description**: Function: enable_vcr_tests
- **Line**: 61
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:61](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `invoke_with_cache_read_input`

- **Type**: function
- **Description**: Function: invoke_with_cache_read_input
- **Line**: 64
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:64](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `invoke_with_reasoning_output`

- **Type**: function
- **Description**: Function: invoke_with_reasoning_output
- **Line**: 77
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:77](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `supported_usage_metadata_details`

- **Type**: function
- **Description**: Function: supported_usage_metadata_details
- **Line**: 44
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:44](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `supports_anthropic_inputs`

- **Type**: function
- **Description**: Function: supports_anthropic_inputs
- **Line**: 40
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:40](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `supports_audio_inputs`

- **Type**: function
- **Description**: Function: supports_audio_inputs
- **Line**: 154
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:154](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `supports_image_inputs`

- **Type**: function
- **Description**: Function: supports_image_inputs
- **Line**: 28
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:28](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `supports_image_urls`

- **Type**: function
- **Description**: Function: supports_image_urls
- **Line**: 32
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:32](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `supports_json_mode`

- **Type**: function
- **Description**: Function: supports_json_mode
- **Line**: 36
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:36](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `supports_pdf_inputs`

- **Type**: function
- **Description**: Function: supports_pdf_inputs
- **Line**: 86
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:86](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`

#### `test_audio_model`

- **Type**: function
- **Description**: Function: test_audio_model
- **Line**: 136
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:136](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: 

#### `test_openai_pdf_inputs`

- **Type**: function
- **Description**: Test that the model can process PDF inputs.
- **Line**: 92
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py:92](../libs/partners/openai/tests/integration_tests/chat_models/test_base_standard_docs.md)
- **Arguments**: `self`, `model`

### Imports

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

#### `httpx`

- **Type**: import
- **Description**: Imported module or function: httpx

#### `langchain_core.language_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_openai.ChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.ChatOpenAI

#### `langchain_tests.integration_tests.ChatModelIntegrationTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.integration_tests.ChatModelIntegrationTests

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `ChatModelIntegrationTests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `README`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `Standard`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `__file__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `alloy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `application`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `audio`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `audio_input`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `audio_output`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `b64encode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `cache_creation_input`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `cache_read_input`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `cached`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `crisis`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `decode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `delay`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `dummy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `early`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `economic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `ecosystem`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `either`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `explain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py

#### `file_data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_base_standard.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
