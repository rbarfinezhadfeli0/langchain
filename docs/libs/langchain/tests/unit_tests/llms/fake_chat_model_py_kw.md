# Keywords: libs/langchain/tests/unit_tests/llms/fake_chat_model.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/llms/fake_chat_model.py`.

---

### Classs

#### `FakeChatModel`

- **Type**: class
- **Description**: Fake Chat Model wrapper for testing purposes.
- **Line**: 22
- **Reference**: [libs/langchain/tests/unit_tests/llms/fake_chat_model.py:22](../libs/langchain/tests/unit_tests/llms/fake_chat_model_docs.md)
- **Methods**: `_call`, `_llm_type`, `_identifying_params`

#### `GenericFakeChatModel`

- **Type**: class
- **Description**: A generic fake chat model that can be used to test the chat model interface.

* Chat model should be usable in both sync and async tests
* Invokes `on_llm_new_token` to allow for testing of callback r
- **Line**: 57
- **Reference**: [libs/langchain/tests/unit_tests/llms/fake_chat_model.py:57](../libs/langchain/tests/unit_tests/llms/fake_chat_model_docs.md)
- **Methods**: `_generate`, `_stream`, `_llm_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 26
- **Reference**: [libs/langchain/tests/unit_tests/llms/fake_chat_model.py:26](../libs/langchain/tests/unit_tests/llms/fake_chat_model_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_generate`

- **Type**: function
- **Description**: Top Level call.
- **Line**: 83
- **Reference**: [libs/langchain/tests/unit_tests/llms/fake_chat_model.py:83](../libs/langchain/tests/unit_tests/llms/fake_chat_model_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_identifying_params`

- **Type**: function
- **Description**: Function: _identifying_params
- **Line**: 53
- **Reference**: [libs/langchain/tests/unit_tests/llms/fake_chat_model.py:53](../libs/langchain/tests/unit_tests/llms/fake_chat_model_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 221
- **Reference**: [libs/langchain/tests/unit_tests/llms/fake_chat_model.py:221](../libs/langchain/tests/unit_tests/llms/fake_chat_model_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Stream the output of the model.
- **Line**: 95
- **Reference**: [libs/langchain/tests/unit_tests/llms/fake_chat_model.py:95](../libs/langchain/tests/unit_tests/llms/fake_chat_model_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.manager.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForLLMRun

#### `langchain_core.language_models.chat_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.BaseChatModel

#### `langchain_core.language_models.chat_models.SimpleChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.SimpleChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.ChatGenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGenerationChunk

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Break`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Callables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Includes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Invokes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Level`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `SimpleChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Special`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Stream`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `Streaming`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `_agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `_astream`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `breaking`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `capture`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `chat_result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py

#### `chunk_position`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/llms/fake_chat_model.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
