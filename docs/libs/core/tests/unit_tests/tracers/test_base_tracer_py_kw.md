# Keywords: libs/core/tests/unit_tests/tracers/test_base_tracer.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/tracers/test_base_tracer.py`.

---

### Classs

#### `FakeTracer`

- **Type**: class
- **Description**: Fake tracer that records LangChain execution.
- **Line**: 27
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:27](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Methods**: `__init__`, `_persist_run`

#### `FakeTracerWithLlmErrorCallback`

- **Type**: class
- **Description**: Class definition: FakeTracerWithLlmErrorCallback
- **Line**: 386
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:386](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Methods**: `_on_llm_error`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the tracer.
- **Line**: 30
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:30](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: `self`

#### `_collect_run`

- **Type**: function
- **Description**: Function: _collect_run
- **Line**: 610
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:610](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: `run`

#### `_compare_run_with_error`

- **Type**: function
- **Description**: Function: _compare_run_with_error
- **Line**: 40
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:40](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: `run`, `expected_run`

#### `_get_mock_client`

- **Type**: function
- **Description**: Function: _get_mock_client
- **Line**: 602
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:602](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `_on_llm_error`

- **Type**: function
- **Description**: Function: _on_llm_error
- **Line**: 389
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:389](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run`

- **Type**: function
- **Description**: Persist a run.
- **Line**: 35
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:35](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: `self`, `run`

#### `foo`

- **Type**: function
- **Description**: Function: foo
- **Line**: 615
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:615](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: `x`

#### `some_parent`

- **Type**: function
- **Description**: Function: some_parent
- **Line**: 619
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:619](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: `a`, `b`

#### `test_traceable_to_tracing`

- **Type**: function
- **Description**: Function: test_traceable_to_tracing
- **Line**: 607
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:607](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_chain_run`

- **Type**: function
- **Description**: Test tracer on a Chain run.
- **Line**: 162
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:162](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_chain_run_on_error`

- **Type**: function
- **Description**: Test tracer on a Chain run with an error.
- **Line**: 399
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:399](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_chat_model_run`

- **Type**: function
- **Description**: Test tracer on a Chat Model run.
- **Line**: 90
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:90](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_llm_run`

- **Type**: function
- **Description**: Test tracer on an LLM run.
- **Line**: 61
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:61](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_llm_run_errors_no_start`

- **Type**: function
- **Description**: Test tracer on an LLM run without a start.
- **Line**: 121
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:121](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_llm_run_on_error`

- **Type**: function
- **Description**: Test tracer on an LLM run with an error.
- **Line**: 332
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:332](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_llm_run_on_error_callback`

- **Type**: function
- **Description**: Test tracer on an LLM run with an error and a callback.
- **Line**: 363
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:363](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_multiple_llm_runs`

- **Type**: function
- **Description**: Test the tracer with multiple runs.
- **Line**: 130
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:130](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_nested_run`

- **Type**: function
- **Description**: Test tracer on a nested run.
- **Line**: 217
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:217](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_nested_runs_on_error`

- **Type**: function
- **Description**: Test tracer on a nested run with an error.
- **Line**: 459
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:459](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_tool_run`

- **Type**: function
- **Description**: Test tracer on a Tool run.
- **Line**: 190
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:190](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

#### `test_tracer_tool_run_on_error`

- **Type**: function
- **Description**: Test tracer on a Tool run with an error.
- **Line**: 429
- **Reference**: [libs/core/tests/unit_tests/tracers/test_base_tracer.py:429](../libs/core/tests/unit_tests/tracers/test_base_tracer_docs.md)
- **Arguments**: 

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

#### `langchain_core.callbacks.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManager

#### `langchain_core.exceptions.TracerException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.TracerException

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_core.runnables.chain`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.chain

#### `langchain_core.tracers.base.BaseTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.base.BaseTracer

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `langsmith`

- **Type**: import
- **Description**: Imported module or function: langsmith

#### `langsmith.Client`

- **Type**: import
- **Description**: Imported module or function: langsmith.Client

#### `langsmith.traceable`

- **Type**: import
- **Description**: Imported module or function: langsmith.traceable

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `unittest.mock.MagicMock`

- **Type**: import
- **Description**: Imported module or function: unittest.mock.MagicMock

#### `uuid.uuid4`

- **Type**: import
- **Description**: Imported module or function: uuid.uuid4

### Identifiers

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Child`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `MagicMock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Persist`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `SERIALIZED`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `TracerException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `as_runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `chain_uuid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `chat_model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `child_runs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `collected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `compare_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `datetime`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `dotted_order`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py

#### `enabled`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_base_tracer.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
