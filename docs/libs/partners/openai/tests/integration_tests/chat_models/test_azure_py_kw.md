# Keywords: libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/integration_tests/chat_models/test_azure.py`.

---

### Classs

#### `Foo`

- **Type**: class
- **Description**: Class definition: Foo
- **Line**: 270
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:270](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Methods**: 

#### `_FakeCallback`

- **Type**: class
- **Description**: Class definition: _FakeCallback
- **Line**: 107
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:107](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Methods**: `on_llm_end`

### Functions

#### `_get_llm`

- **Type**: function
- **Description**: Function: _get_llm
- **Line**: 32
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:32](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: 

#### `llm`

- **Type**: function
- **Description**: Function: llm
- **Line**: 44
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:44](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: 

#### `on_llm_end`

- **Type**: function
- **Description**: Function: on_llm_end
- **Line**: 110
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:110](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: `self`

#### `test_chat_openai`

- **Type**: function
- **Description**: Test AzureChatOpenAI wrapper.
- **Line**: 48
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:48](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_chat_openai_generate`

- **Type**: function
- **Description**: Test AzureChatOpenAI wrapper with generate.
- **Line**: 57
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:57](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: 

#### `test_chat_openai_multiple_completions`

- **Type**: function
- **Description**: Test AzureChatOpenAI wrapper with multiple completions.
- **Line**: 73
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:73](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: 

#### `test_chat_openai_streaming`

- **Type**: function
- **Description**: Test that streaming correctly invokes on_llm_new_token callback.
- **Line**: 86
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:86](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: 

#### `test_chat_openai_streaming_generation_info`

- **Type**: function
- **Description**: Test that generation info is preserved when streaming.
- **Line**: 104
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:104](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: 

#### `test_json_mode`

- **Type**: function
- **Description**: Function: test_json_mode
- **Line**: 234
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:234](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_batch`

- **Type**: function
- **Description**: Test batch tokens from AzureChatOpenAI.
- **Line**: 208
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:208](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_invoke`

- **Type**: function
- **Description**: Test invoke tokens from AzureChatOpenAI.
- **Line**: 226
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:226](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_streaming`

- **Type**: function
- **Description**: Test streaming tokens from OpenAI.
- **Line**: 165
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:165](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_stream_response_format`

- **Type**: function
- **Description**: Function: test_stream_response_format
- **Line**: 274
- **Reference**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure.py:274](../libs/partners/openai/tests/integration_tests/chat_models/test_azure_docs.md)
- **Arguments**: `llm`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.callbacks.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManager

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.BaseMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessageChunk

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_openai.AzureChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.AzureChatOpenAI

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.fake.callbacks.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.fake.callbacks.FakeCallbackHandler

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `AzureChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `Pickle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `Rick`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `_generate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `azure_endpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `callback_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `callback_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `completions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `deployment_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/chat_models/test_azure.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
