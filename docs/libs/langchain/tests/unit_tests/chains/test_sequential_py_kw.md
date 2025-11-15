# Keywords: libs/langchain/tests/unit_tests/chains/test_sequential.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/chains/test_sequential.py`.

---

### Classs

#### `FakeChain`

- **Type**: class
- **Description**: Fake Chain for testing purposes.
- **Line**: 19
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:19](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Methods**: `input_keys`, `output_keys`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 36
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:36](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `input_keys`

- **Type**: function
- **Description**: Input keys this chain returns.
- **Line**: 26
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:26](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Input keys this chain returns.
- **Line**: 31
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:31](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: `self`

#### `test_multi_input_errors`

- **Type**: function
- **Description**: Test simple sequential errors if multiple input variables are expected.
- **Line**: 245
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:245](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_multi_output_errors`

- **Type**: function
- **Description**: Test simple sequential errors if multiple output variables are expected.
- **Line**: 256
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:256](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_bad_outputs`

- **Type**: function
- **Description**: Test error is raised when bad outputs are specified.
- **Line**: 155
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:155](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_internal_chain_use_memory`

- **Type**: function
- **Description**: Test sequential usage with memory for one of the internal chains.
- **Line**: 113
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:113](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_missing_inputs`

- **Type**: function
- **Description**: Test error is raised when input variables are missing.
- **Line**: 143
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:143](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_overlapping_inputs`

- **Type**: function
- **Description**: Test error is raised when input variables are overlapping.
- **Line**: 187
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:187](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_usage_memory`

- **Type**: function
- **Description**: Test sequential usage with memory.
- **Line**: 84
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:84](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_usage_multiple_inputs`

- **Type**: function
- **Description**: Test sequential on multiple input chains.
- **Line**: 70
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:70](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_usage_multiple_outputs`

- **Type**: function
- **Description**: Test sequential usage on multiple output chains.
- **Line**: 130
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:130](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_usage_single_inputs`

- **Type**: function
- **Description**: Test sequential on single input chains.
- **Line**: 60
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:60](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_sequential_valid_outputs`

- **Type**: function
- **Description**: Test chain runs when valid outputs are specified.
- **Line**: 173
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:173](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

#### `test_simple_sequential_functionality`

- **Type**: function
- **Description**: Test simple sequential functionality.
- **Line**: 198
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_sequential.py:198](../libs/langchain/tests/unit_tests/chains/test_sequential_docs.md)
- **Arguments**: 

### Imports

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.sequential.SequentialChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.sequential.SequentialChain

#### `langchain_classic.chains.sequential.SimpleSequentialChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.sequential.SimpleSequentialChain

#### `langchain_classic.memory.ConversationBufferMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.ConversationBufferMemory

#### `langchain_classic.memory.simple.SimpleMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.simple.SimpleMemory

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.manager.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForChainRun

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `ConversationBufferMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `HEYYY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `OUTPUT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `SequentialChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `SimpleMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `SimplePipeline`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `SimpleSequentialChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `Value`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `chain_1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `chain_2`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `chain_3`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `entire`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_sequential.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
