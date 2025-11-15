# Keywords: libs/langchain/tests/unit_tests/chains/test_base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/chains/test_base.py`.

---

### Classs

#### `FakeChain`

- **Type**: class
- **Description**: Fake chain class for testing purposes.
- **Line**: 41
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:41](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Methods**: `input_keys`, `output_keys`, `_call`

#### `FakeMemory`

- **Type**: class
- **Description**: Fake memory class for testing purposes.
- **Line**: 18
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:18](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Methods**: `memory_variables`, `load_memory_variables`, `save_context`, `clear`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 59
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:59](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `clear`

- **Type**: function
- **Description**: Pass.
- **Line**: 37
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:37](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: `self`

#### `input_keys`

- **Type**: function
- **Description**: Input keys.
- **Line**: 49
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:49](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return baz variable.
- **Line**: 27
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:27](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: Return baz variable.
- **Line**: 22
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:22](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Output key of bar.
- **Line**: 54
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:54](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Pass.
- **Line**: 34
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:34](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

#### `test_bad_inputs`

- **Type**: function
- **Description**: Test errors are raised if input keys are not found.
- **Line**: 69
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:69](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_bad_outputs`

- **Type**: function
- **Description**: Test errors are raised if outputs keys are not found.
- **Line**: 76
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:76](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_correct_call`

- **Type**: function
- **Description**: Test correct call of fake chain.
- **Line**: 94
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:94](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_manually_specify_rid`

- **Type**: function
- **Description**: Function: test_manually_specify_rid
- **Line**: 199
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:199](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_multiple_output_keys_error`

- **Type**: function
- **Description**: Test run with multiple output keys errors as expected.
- **Line**: 154
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:154](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_arg_with_memory`

- **Type**: function
- **Description**: Test run method works when arg is passed.
- **Line**: 164
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:164](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_args_and_kwargs_error`

- **Type**: function
- **Description**: Test run method with args and kwargs.
- **Line**: 143
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:143](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_info`

- **Type**: function
- **Description**: Test that run_info is returned properly when specified.
- **Line**: 85
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:85](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_kwargs`

- **Type**: function
- **Description**: Test run method with kwargs.
- **Line**: 129
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:129](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_kwargs_error`

- **Type**: function
- **Description**: Test run method with kwargs errors as expected.
- **Line**: 136
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:136](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_multiple_args_error`

- **Type**: function
- **Description**: Test run method with multiple args errors as expected.
- **Line**: 122
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:122](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_single_arg`

- **Type**: function
- **Description**: Test run method with single arg.
- **Line**: 115
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:115](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_with_callback`

- **Type**: function
- **Description**: Test run method works when callback manager is passed.
- **Line**: 170
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:170](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_with_callback_and_input_error`

- **Type**: function
- **Description**: Test callback manager catches run validation input error.
- **Line**: 183
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:183](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_run_with_callback_and_output_error`

- **Type**: function
- **Description**: Test callback manager catches run validation output error.
- **Line**: 230
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:230](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_single_input_correct`

- **Type**: function
- **Description**: Test passing single input works.
- **Line**: 101
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:101](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

#### `test_single_input_error`

- **Type**: function
- **Description**: Test passing single input errors as expected.
- **Line**: 108
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_base.py:108](../libs/langchain/tests/unit_tests/chains/test_base_docs.md)
- **Arguments**: 

### Imports

#### `langchain_classic.base_memory.BaseMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.base_memory.BaseMemory

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.schema.RUN_KEY`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.schema.RUN_KEY

#### `langchain_core.callbacks.manager.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForChainRun

#### `langchain_core.tracers.context.collect_runs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.context.collect_runs

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

### Identifiers

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Pass`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `base_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `be_correct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `catches`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `collect_runs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `correct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `escape`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `exactly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `fake_callback_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `foobar`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
