# Keywords: libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py`.

---

### Classs

#### `TestOpenAIResponses`

- **Type**: class
- **Description**: Class definition: TestOpenAIResponses
- **Line**: 18
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:18](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Methods**: `chat_model_class`, `chat_model_params`, `supports_image_tool_message`, `test_stop_sequence`, `invoke_with_cache_read_input`, `invoke_with_reasoning_output`, `test_openai_pdf_inputs`, `supports_pdf_tool_message`, `test_openai_pdf_tool_messages`

### Functions

#### `_invoke`

- **Type**: function
- **Description**: Function: _invoke
- **Line**: 130
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:130](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `llm`, `input_`, `stream`

#### `chat_model_class`

- **Type**: function
- **Description**: Function: chat_model_class
- **Line**: 20
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:20](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`

#### `chat_model_params`

- **Type**: function
- **Description**: Function: chat_model_params
- **Line**: 24
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:24](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`

#### `invoke_with_cache_read_input`

- **Type**: function
- **Description**: Function: invoke_with_cache_read_input
- **Line**: 35
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:35](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`

#### `invoke_with_reasoning_output`

- **Type**: function
- **Description**: Function: invoke_with_reasoning_output
- **Line**: 48
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:48](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`

#### `random_pdf`

- **Type**: function
- **Description**: Return a random PDF.
- **Line**: 123
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:123](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: 

#### `supports_image_tool_message`

- **Type**: function
- **Description**: Function: supports_image_tool_message
- **Line**: 28
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:28](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`

#### `supports_pdf_tool_message`

- **Type**: function
- **Description**: Function: supports_pdf_tool_message
- **Line**: 82
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:82](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`

#### `test_openai_pdf_inputs`

- **Type**: function
- **Description**: Test that the model can process PDF inputs.
- **Line**: 58
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:58](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`, `model`

#### `test_openai_pdf_tool_messages`

- **Type**: function
- **Description**: Test that the model can process PDF inputs in `ToolMessage` objects.
- **Line**: 87
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:87](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
- **Arguments**: `self`, `model`

#### `test_stop_sequence`

- **Type**: function
- **Description**: Function: test_stop_sequence
- **Line**: 32
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py:32](../libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard_docs.md)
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

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_openai.ChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.ChatOpenAI

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.integration_tests.chat_models.test_base_standard.TestOpenAIStandard`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.chat_models.test_base_standard.TestOpenAIStandard

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `README`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `Responses`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `Standard`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `TestOpenAIStandard`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `__file__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `additionally`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `application`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `auto`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `b64encode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `bind_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `building`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `cached`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `content_blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `decode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `delay`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `dummy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `effort`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `extras`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `file_url`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `filename`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `files`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `first`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

#### `flaky`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
