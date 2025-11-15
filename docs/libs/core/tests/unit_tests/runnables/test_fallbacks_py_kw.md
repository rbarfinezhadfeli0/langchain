# Keywords: libs/core/tests/unit_tests/runnables/test_fallbacks.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/runnables/test_fallbacks.py`.

---

### Classs

#### `FakeModel`

- **Type**: class
- **Description**: Class definition: FakeModel
- **Line**: 354
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:354](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Methods**: `_generate`, `bind_tools`, `_llm_type`

#### `FakeStructuredOutputModel`

- **Type**: class
- **Description**: Class definition: FakeStructuredOutputModel
- **Line**: 321
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:321](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Methods**: `_generate`, `bind_tools`, `with_structured_output`, `_llm_type`

### Functions

#### `_assert_potential_error`

- **Type**: function
- **Description**: Function: _assert_potential_error
- **Line**: 117
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:117](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `actual`, `expected`

#### `_dont_raise_error`

- **Type**: function
- **Description**: Function: _dont_raise_error
- **Line**: 65
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:65](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `inputs`

#### `_error`

- **Type**: function
- **Description**: Function: _error
- **Line**: 264
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:264](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `msg`

#### `_generate`

- **Type**: function
- **Description**: Top Level call.
- **Line**: 358
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:358](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_generate_delayed_error`

- **Type**: function
- **Description**: Function: _generate_delayed_error
- **Line**: 273
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:273](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `_`

#### `_generate_immediate_error`

- **Type**: function
- **Description**: Function: _generate_immediate_error
- **Line**: 268
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:268](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `_`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 377
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:377](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `self`

#### `_raise_error`

- **Type**: function
- **Description**: Function: _raise_error
- **Line**: 61
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:61](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `_`

#### `_runnable`

- **Type**: function
- **Description**: Function: _runnable
- **Line**: 104
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:104](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `inputs`

#### `bind_tools`

- **Type**: function
- **Description**: Function: bind_tools
- **Line**: 369
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:369](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `self`, `tools`

#### `chain`

- **Type**: function
- **Description**: Function: chain
- **Line**: 51
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:51](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `chain_pass_exceptions`

- **Type**: function
- **Description**: Function: chain_pass_exceptions
- **Line**: 72
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:72](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `llm`

- **Type**: function
- **Description**: Function: llm
- **Line**: 34
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:34](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `llm_multi`

- **Type**: function
- **Description**: Function: llm_multi
- **Line**: 42
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:42](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `test_batch`

- **Type**: function
- **Description**: Function: test_batch
- **Line**: 166
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:166](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `test_fallbacks`

- **Type**: function
- **Description**: Function: test_fallbacks
- **Line**: 83
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:83](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `runnable`, `request`, `snapshot`

#### `test_fallbacks_getattr`

- **Type**: function
- **Description**: Function: test_fallbacks_getattr
- **Line**: 381
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:381](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `test_fallbacks_getattr_runnable_output`

- **Type**: function
- **Description**: Function: test_fallbacks_getattr_runnable_output
- **Line**: 391
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:391](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `test_fallbacks_stream`

- **Type**: function
- **Description**: Function: test_fallbacks_stream
- **Line**: 278
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:278](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `test_invoke_with_exception_key`

- **Type**: function
- **Description**: Function: test_invoke_with_exception_key
- **Line**: 125
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:125](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: 

#### `with_structured_output`

- **Type**: function
- **Description**: Function: with_structured_output
- **Line**: 344
- **Reference**: [libs/core/tests/unit_tests/runnables/test_fallbacks.py:344](../libs/core/tests/unit_tests/runnables/test_fallbacks_docs.md)
- **Arguments**: `self`, `schema`

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.language_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseChatModel

#### `langchain_core.language_models.FakeListLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.FakeListLLM

#### `langchain_core.language_models.LanguageModelInput`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelInput

#### `langchain_core.load.dumps`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dumps

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnableBinding`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableBinding

#### `langchain_core.runnables.RunnableGenerator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableGenerator

#### `langchain_core.runnables.RunnableLambda`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableLambda

#### `langchain_core.runnables.RunnableParallel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableParallel

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

#### `langchain_core.runnables.RunnableWithFallbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableWithFallbacks

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `syrupy.assertion.SnapshotAssertion`

- **Type**: import
- **Description**: Imported module or function: syrupy.assertion.SnapshotAssertion

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `FakeListLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `Level`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `RunnableBinding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `RunnableGenerator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `RunnableParallel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `RunnableWithFallbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `SnapshotAssertion`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `_agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `_agenerate_delayed_error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `_agenerate_immediate_error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `assertion`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `bind`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `delayed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_fallbacks.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
