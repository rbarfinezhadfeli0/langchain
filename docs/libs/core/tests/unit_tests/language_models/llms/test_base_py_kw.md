# Keywords: libs/core/tests/unit_tests/language_models/llms/test_base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/language_models/llms/test_base.py`.

---

### Classs

#### `FailingLLM`

- **Type**: class
- **Description**: Class definition: FailingLLM
- **Line**: 104
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:104](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Methods**: `_llm_type`, `_call`

#### `FailingLLMError`

- **Type**: class
- **Description**: FailingLLMError.
- **Line**: 101
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:101](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Methods**: 

#### `LSParamsModel`

- **Type**: class
- **Description**: Class definition: LSParamsModel
- **Line**: 238
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:238](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `ModelWithAsyncStream`

- **Type**: class
- **Description**: Class definition: ModelWithAsyncStream
- **Line**: 205
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:205](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `ModelWithGenerate`

- **Type**: class
- **Description**: Class definition: ModelWithGenerate
- **Line**: 140
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:140](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `ModelWithSyncStream`

- **Type**: class
- **Description**: Class definition: ModelWithSyncStream
- **Line**: 167
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:167](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Methods**: `_generate`, `_stream`, `_llm_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 111
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:111](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 244
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:244](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `run_manager`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 254
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:254](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Stream the output of the model.
- **Line**: 179
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:179](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `eval_response`

- **Type**: function
- **Description**: Function: eval_response
- **Line**: 120
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:120](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: `callback`

#### `test_batch`

- **Type**: function
- **Description**: Function: test_batch
- **Line**: 25
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:25](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: 

#### `test_batch_size`

- **Type**: function
- **Description**: Function: test_batch_size
- **Line**: 43
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:43](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: 

#### `test_get_ls_params`

- **Type**: function
- **Description**: Function: test_get_ls_params
- **Line**: 237
- **Reference**: [libs/core/tests/unit_tests/language_models/llms/test_base.py:237](../libs/core/tests/unit_tests/language_models/llms/test_base_docs.md)
- **Arguments**: 

### Imports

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

#### `langchain_core.language_models.BaseLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLLM

#### `langchain_core.language_models.FakeListLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.FakeListLLM

#### `langchain_core.language_models.LLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LLM

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.outputs.GenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.GenerationChunk

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_core.tracers.context.collect_runs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.context.collect_runs

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.fake.callbacks.BaseFakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.fake.callbacks.BaseFakeCallbackHandler

#### `tests.unit_tests.fake.callbacks.FakeAsyncCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.fake.callbacks.FakeAsyncCallbackHandler

#### `tests.unit_tests.fake.callbacks.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.fake.callbacks.FakeCallbackHandler

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `BaseFakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Dummy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `FakeAsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `FakeListLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Level`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Stream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `_astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `_get_ls_params`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `anything`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `appropriate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `astream_chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `cb_async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `cb_sync`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `collect_runs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `errors_args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/language_models/llms/test_base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
