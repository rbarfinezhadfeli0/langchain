# Keywords: libs/core/langchain_core/language_models/fake.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/language_models/fake.py`.

---

### Classs

#### `FakeListLLM`

- **Type**: class
- **Description**: Fake LLM for testing purposes.
- **Line**: 19
- **Reference**: [libs/core/langchain_core/language_models/fake.py:19](../libs/core/langchain_core/language_models/fake_docs.md)
- **Methods**: `_llm_type`, `_call`, `_identifying_params`

#### `FakeListLLMError`

- **Type**: class
- **Description**: Fake error for testing purposes.
- **Line**: 81
- **Reference**: [libs/core/langchain_core/language_models/fake.py:81](../libs/core/langchain_core/language_models/fake_docs.md)
- **Methods**: 

#### `FakeStreamingListLLM`

- **Type**: class
- **Description**: Fake streaming list LLM for testing purposes.

An LLM that will return responses from a list in order.

This model also supports optionally sleeping between successive
chunks in a streaming implementa
- **Line**: 85
- **Reference**: [libs/core/langchain_core/language_models/fake.py:85](../libs/core/langchain_core/language_models/fake_docs.md)
- **Methods**: `stream`

### Functions

#### `_call`

- **Type**: function
- **Description**: Return next response.
- **Line**: 44
- **Reference**: [libs/core/langchain_core/language_models/fake.py:44](../libs/core/langchain_core/language_models/fake_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_identifying_params`

- **Type**: function
- **Description**: Function: _identifying_params
- **Line**: 77
- **Reference**: [libs/core/langchain_core/language_models/fake.py:77](../libs/core/langchain_core/language_models/fake_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 39
- **Reference**: [libs/core/langchain_core/language_models/fake.py:39](../libs/core/langchain_core/language_models/fake_docs.md)
- **Arguments**: `self`

#### `stream`

- **Type**: function
- **Description**: Function: stream
- **Line**: 98
- **Reference**: [libs/core/langchain_core/language_models/fake.py:98](../libs/core/langchain_core/language_models/fake_docs.md)
- **Arguments**: `self`, `input`, `config`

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

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_core.callbacks.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.language_models.LanguageModelInput`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelInput

#### `langchain_core.language_models.llms.LLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.LLM

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `time`

- **Type**: import
- **Description**: Imported module or function: time

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Ignored`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Internally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Sleep`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `enumerate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `error_on_chunk_number`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `every`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `incremented`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `invocation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/fake.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
