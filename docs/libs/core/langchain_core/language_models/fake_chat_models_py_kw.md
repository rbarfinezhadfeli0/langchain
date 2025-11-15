# Keywords: libs/core/langchain_core/language_models/fake_chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/language_models/fake_chat_models.py`.

---

### Classs

#### `FakeChatModel`

- **Type**: class
- **Description**: Fake Chat Model wrapper for testing purposes.
- **Line**: 192
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:192](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Methods**: `_call`, `_llm_type`, `_identifying_params`

#### `FakeListChatModel`

- **Type**: class
- **Description**: Fake chat model for testing purposes.
- **Line**: 59
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:59](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Methods**: `_llm_type`, `_call`, `_stream`, `_identifying_params`, `batch`

#### `FakeListChatModelError`

- **Type**: class
- **Description**: Fake error for testing purposes.
- **Line**: 55
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:55](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Methods**: 

#### `FakeMessagesListChatModel`

- **Type**: class
- **Description**: Fake chat model for testing purposes.
- **Line**: 21
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:21](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `GenericFakeChatModel`

- **Type**: class
- **Description**: Generic fake chat model that can be used to test the chat model interface.

* Chat model should be usable in both sync and async tests
* Invokes `on_llm_new_token` to allow for testing of callback rel
- **Line**: 227
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:227](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Methods**: `_generate`, `_stream`, `_llm_type`

#### `ParrotFakeChatModel`

- **Type**: class
- **Description**: Generic fake chat model that can be used to test the chat model interface.

* Chat model should be usable in both sync and async tests
- **Line**: 374
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:374](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Methods**: `_generate`, `_llm_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 196
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:196](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 382
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:382](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_identifying_params`

- **Type**: function
- **Description**: Function: _identifying_params
- **Line**: 223
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:223](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 392
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:392](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 266
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:266](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `batch`

- **Type**: function
- **Description**: Function: batch
- **Line**: 158
- **Reference**: [libs/core/langchain_core/language_models/fake_chat_models.py:158](../libs/core/langchain_core/language_models/fake_chat_models_docs.md)
- **Arguments**: `self`, `inputs`, `config`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `langchain_core.callbacks.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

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

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Callables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Cycle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Includes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Internally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Invokes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `SimpleChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Sleep`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Special`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `Streaming`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `_agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `_astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake_chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
