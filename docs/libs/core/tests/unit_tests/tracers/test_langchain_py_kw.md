# Keywords: libs/core/tests/unit_tests/tracers/test_langchain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/tracers/test_langchain.py`.

---

### Functions

#### `mock_create_run`

- **Type**: function
- **Description**: Function: mock_create_run
- **Line**: 135
- **Reference**: [libs/core/tests/unit_tests/tracers/test_langchain.py:135](../libs/core/tests/unit_tests/tracers/test_langchain_docs.md)
- **Arguments**: 

#### `new_persist_run_single`

- **Type**: function
- **Description**: Function: new_persist_run_single
- **Line**: 33
- **Reference**: [libs/core/tests/unit_tests/tracers/test_langchain.py:33](../libs/core/tests/unit_tests/tracers/test_langchain_docs.md)
- **Arguments**: `run`

#### `test_correct_get_tracer_project`

- **Type**: function
- **Description**: Function: test_correct_get_tracer_project
- **Line**: 122
- **Reference**: [libs/core/tests/unit_tests/tracers/test_langchain.py:122](../libs/core/tests/unit_tests/tracers/test_langchain_docs.md)
- **Arguments**: `envvars`, `expected_project_name`

#### `test_example_id_assignment_threadsafe`

- **Type**: function
- **Description**: Test that example assigned at callback start/end is honored.
- **Line**: 19
- **Reference**: [libs/core/tests/unit_tests/tracers/test_langchain.py:19](../libs/core/tests/unit_tests/tracers/test_langchain_docs.md)
- **Arguments**: 

#### `test_log_lock`

- **Type**: function
- **Description**: Test that example assigned at callback start/end is honored.
- **Line**: 84
- **Reference**: [libs/core/tests/unit_tests/tracers/test_langchain.py:84](../libs/core/tests/unit_tests/tracers/test_langchain_docs.md)
- **Arguments**: 

#### `test_tracer_with_run_tree_parent`

- **Type**: function
- **Description**: Function: test_tracer_with_run_tree_parent
- **Line**: 65
- **Reference**: [libs/core/tests/unit_tests/tracers/test_langchain.py:65](../libs/core/tests/unit_tests/tracers/test_langchain_docs.md)
- **Arguments**: 

### Imports

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_core.tracers.langchain.LangChainTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.langchain.LangChainTracer

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `langsmith.Client`

- **Type**: import
- **Description**: Imported module or function: langsmith.Client

#### `langsmith.run_trees.RunTree`

- **Type**: import
- **Description**: Imported module or function: langsmith.run_trees.RunTree

#### `langsmith.utils.get_env_var`

- **Type**: import
- **Description**: Imported module or function: langsmith.utils.get_env_var

#### `langsmith.utils.get_tracer_project`

- **Type**: import
- **Description**: Imported module or function: langsmith.utils.get_tracer_project

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `threading`

- **Type**: import
- **Description**: Imported module or function: threading

#### `time`

- **Type**: import
- **Description**: Imported module or function: time

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `unittest`

- **Type**: import
- **Description**: Imported module or function: unittest

#### `unittest.mock`

- **Type**: import
- **Description**: Imported module or function: unittest.mock

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `LangChainTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `MagicMock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `MonkeyPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `RunTree`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `_persist_run_single`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `a5fd`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `aef6`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `assigned`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `bdbc`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `bf6cd3a98055`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `cache_clear`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `child`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `child_runs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `create_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `dotted_order`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `e5ca`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `envvars`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `example_1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `example_2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `example_id`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `example_id_1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `example_id_2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `example_ids`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `expected_example_ids`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `expected_project_name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `f1f9fa53`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `generations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `get_env_var`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `get_tracer_project`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `honored`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/tracers/test_langchain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
