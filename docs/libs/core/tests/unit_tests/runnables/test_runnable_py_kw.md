# Keywords: libs/core/tests/unit_tests/runnables/test_runnable.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/runnables/test_runnable.py`.

---

### Classs

#### `AsyncGen`

- **Type**: class
- **Description**: Class definition: AsyncGen
- **Line**: 4891
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:4891](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: 

#### `ControlledExceptionRunnable`

- **Type**: class
- **Description**: Class definition: ControlledExceptionRunnable
- **Line**: 4313
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:4313](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `__init__`, `invoke`

#### `CustomChatModel`

- **Type**: class
- **Description**: Class definition: CustomChatModel
- **Line**: 5677
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:5677](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: 

#### `CustomRunnable`

- **Type**: class
- **Description**: Class definition: CustomRunnable
- **Line**: 5524
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:5524](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `invoke`

#### `FakeRetriever`

- **Type**: class
- **Description**: Class definition: FakeRetriever
- **Line**: 203
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:203](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `_get_relevant_documents`

#### `FakeRunnable`

- **Type**: class
- **Description**: Class definition: FakeRunnable
- **Line**: 179
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:179](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `invoke`

#### `FakeRunnableSerializable`

- **Type**: class
- **Description**: Class definition: FakeRunnableSerializable
- **Line**: 190
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:190](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `invoke`

#### `FakeSplitIntoListParser`

- **Type**: class
- **Description**: Parse the output of an LLM call to a comma-separated list.
- **Line**: 3793
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:3793](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `is_lc_serializable`, `get_format_instructions`, `parse`

#### `FakeTracer`

- **Type**: class
- **Description**: Fake tracer that records LangChain execution.

It replaces run IDs with deterministic UUIDs for snapshotting.
- **Line**: 94
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:94](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `__init__`, `_replace_uuid`, `_replace_message_id`, `_copy_run`, `_persist_run`, `flattened_runs`, `run_ids`

#### `Foo`

- **Type**: class
- **Description**: Class definition: Foo
- **Line**: 5736
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:5736](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: 

#### `InputData`

- **Type**: class
- **Description**: Class definition: InputData
- **Line**: 5739
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:5739](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: 

#### `InputType`

- **Type**: class
- **Description**: Class definition: InputType
- **Line**: 726
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:726](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: 

#### `MyHandler`

- **Type**: class
- **Description**: Class definition: MyHandler
- **Line**: 5632
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:5632](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: `on_chain_error`, `on_chain_end`

#### `OutputType`

- **Type**: class
- **Description**: Class definition: OutputType
- **Line**: 600
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:600](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 4314
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:4314](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Arguments**: `self`, `fail_starts_with`

#### `_batch`

- **Type**: function
- **Description**: Function: _batch
- **Line**: 4182
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:4182](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Arguments**: `self`, `inputs`

#### `_copy_run`

- **Type**: function
- **Description**: Function: _copy_run
- **Line**: 132
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:132](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Arguments**: `self`, `run`

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 205
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:205](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Arguments**: `self`, `query`

#### `_get_run_log`

- **Type**: function
- **Description**: Get run log.
- **Line**: 5426
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:5426](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Arguments**: `run_log_patches`

#### `_lambda`

- **Type**: function
- **Description**: Function: _lambda
- **Line**: 3977
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable.py:3977](../libs/core/tests/unit_tests/runnables/test_runnable_docs.md)
- **Arguments**: `x`

### Identifiers

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ANN001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ANN202`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `AddableDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `AnyStr`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Bugfix`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ChatPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `CommaSeparatedListOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `CommaSeparatedListOutputParserOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ConfigError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ConfigurableField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ConfigurableFieldMultiOption`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ConfigurableFieldSingleOption`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `ConsoleCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `E731`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Fail`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `FakeListChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `FakeListLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `FakeListLLMOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `FakeRetrieverInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py

#### `FakeRetrieverOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
