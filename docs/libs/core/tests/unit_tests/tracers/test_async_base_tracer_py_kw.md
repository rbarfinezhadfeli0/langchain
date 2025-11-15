# Keywords: libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/tracers/test_async_base_tracer.py`.

---

### Classs

#### `FakeAsyncTracer`

- **Type**: class
- **Description**: Fake tracer to test async based tracers.
- **Line**: 23
- **Reference**: [libs/core/tests/unit_tests/tracers/test_async_base_tracer.py:23](../libs/core/tests/unit_tests/tracers/test_async_base_tracer_docs.md)
- **Methods**: `__init__`

#### `FakeTracerWithLlmErrorCallback`

- **Type**: class
- **Description**: Class definition: FakeTracerWithLlmErrorCallback
- **Line**: 383
- **Reference**: [libs/core/tests/unit_tests/tracers/test_async_base_tracer.py:383](../libs/core/tests/unit_tests/tracers/test_async_base_tracer_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the tracer.
- **Line**: 26
- **Reference**: [libs/core/tests/unit_tests/tracers/test_async_base_tracer.py:26](../libs/core/tests/unit_tests/tracers/test_async_base_tracer_docs.md)
- **Arguments**: `self`

#### `_compare_run_with_error`

- **Type**: function
- **Description**: Function: _compare_run_with_error
- **Line**: 35
- **Reference**: [libs/core/tests/unit_tests/tracers/test_async_base_tracer.py:35](../libs/core/tests/unit_tests/tracers/test_async_base_tracer_docs.md)
- **Arguments**: `run`, `expected_run`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `datetime.timezone`

- **Type**: import
- **Description**: Imported module or function: datetime.timezone

#### `freezegun.freeze_time`

- **Type**: import
- **Description**: Imported module or function: freezegun.freeze_time

#### `langchain_core.callbacks.AsyncCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManager

#### `langchain_core.exceptions.TracerException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.TracerException

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_core.tracers.base.AsyncBaseTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.base.AsyncBaseTracer

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `uuid.uuid4`

- **Type**: import
- **Description**: Imported module or function: uuid.uuid4

### Identifiers

#### `AsyncBaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `SERIALIZED`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `TracerException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `_on_llm_error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `_persist_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `chain_uuid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `chat_model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `child_runs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `compare_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `datetime`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `dotted_order`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `end_time`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `error_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `events`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py

#### `exclude`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_async_base_tracer.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
