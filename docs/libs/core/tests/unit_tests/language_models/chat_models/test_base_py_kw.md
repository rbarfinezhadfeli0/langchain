# Keywords: libs/core/tests/unit_tests/language_models/chat_models/test_base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/language_models/chat_models/test_base.py`.

---

### Classs

#### `FakeChatModelStartTracer`

- **Type**: class
- **Description**: Class definition: FakeChatModelStartTracer
- **Line**: 473
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:473](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `__init__`, `on_chat_model_start`

#### `FakeTracer`

- **Type**: class
- **Description**: Class definition: FakeTracer
- **Line**: 311
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:311](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `__init__`, `_persist_run`

#### `LSParamsModel`

- **Type**: class
- **Description**: Class definition: LSParamsModel
- **Line**: 1170
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1170](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_generate`, `_stream`, `_llm_type`

#### `MockAPIError`

- **Type**: class
- **Description**: Mock API error with response attribute.
- **Line**: 1271
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1271](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `__init__`

#### `MockResponse`

- **Type**: class
- **Description**: Mock response for testing _generate_response_from_error.
- **Line**: 1240
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1240](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `__init__`, `json`, `text`

#### `ModelWithAsyncStream`

- **Type**: class
- **Description**: Class definition: ModelWithAsyncStream
- **Line**: 271
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:271](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `ModelWithGenerate`

- **Type**: class
- **Description**: Class definition: ModelWithGenerate
- **Line**: 185
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:185](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `ModelWithSyncStream`

- **Type**: class
- **Description**: Class definition: ModelWithSyncStream
- **Line**: 219
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:219](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_generate`, `_stream`, `_llm_type`

#### `MyModel`

- **Type**: class
- **Description**: Class definition: MyModel
- **Line**: 1228
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1228](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_llm_type`

#### `NoStreamingModel`

- **Type**: class
- **Description**: Class definition: NoStreamingModel
- **Line**: 351
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:351](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `StreamingModel`

- **Type**: class
- **Description**: Class definition: StreamingModel
- **Line**: 367
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:367](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_stream`

#### `_AnotherFakeChatModel`

- **Type**: class
- **Description**: Class definition: _AnotherFakeChatModel
- **Line**: 922
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:922](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Methods**: `_llm_type`, `_generate`, `_stream`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 1274
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1274](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Arguments**: `self`, `message`, `response`

#### `_content_blocks_equal_ignore_id`

- **Type**: function
- **Description**: Compare content blocks, ignoring auto-generated `id` fields.

Args:
    actual: Actual content from response (string or list of content blocks).
    expected: Expected content to compare against (stri
- **Line**: 51
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:51](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Arguments**: `actual`, `expected`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 1175
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1175](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 1232
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1232](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Arguments**: `self`

#### `_persist_run`

- **Type**: function
- **Description**: Persist a run.
- **Line**: 316
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:316](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Arguments**: `self`, `run`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 1185
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:1185](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `eval_response`

- **Type**: function
- **Description**: Function: eval_response
- **Line**: 151
- **Reference**: [libs/core/tests/unit_tests/language_models/chat_models/test_base.py:151](../libs/core/tests/unit_tests/language_models/chat_models/test_base_docs.md)
- **Arguments**: `callback`, `i`

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Actual`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `AudioContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `BaseFakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `BaseMessageChunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Compare`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Dummy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Dumy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `FakeAsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `FakeListChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `FakeListChatModelError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `FileContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Level`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `LogStreamCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/chat_models/test_base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
