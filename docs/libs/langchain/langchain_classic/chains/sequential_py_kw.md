# Keywords: libs/langchain/langchain_classic/chains/sequential.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/sequential.py`.

---

### Classs

#### `SequentialChain`

- **Type**: class
- **Description**: Chain where the outputs of one chain feed directly into next.
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/chains/sequential.py:16](../libs/langchain/langchain_classic/chains/sequential_docs.md)
- **Methods**: `input_keys`, `output_keys`, `validate_chains`, `_call`

#### `SimpleSequentialChain`

- **Type**: class
- **Description**: Simple chain where the outputs of one step feed directly into next.
- **Line**: 123
- **Reference**: [libs/langchain/langchain_classic/chains/sequential.py:123](../libs/langchain/langchain_classic/chains/sequential_docs.md)
- **Methods**: `input_keys`, `output_keys`, `validate_chains`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 164
- **Reference**: [libs/langchain/langchain_classic/chains/sequential.py:164](../libs/langchain/langchain_classic/chains/sequential_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `input_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 137
- **Reference**: [libs/langchain/langchain_classic/chains/sequential.py:137](../libs/langchain/langchain_classic/chains/sequential_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return output key.
- **Line**: 142
- **Reference**: [libs/langchain/langchain_classic/chains/sequential.py:142](../libs/langchain/langchain_classic/chains/sequential_docs.md)
- **Arguments**: `self`

#### `validate_chains`

- **Type**: function
- **Description**: Validate that chains are all single input/output.
- **Line**: 147
- **Reference**: [libs/langchain/langchain_classic/chains/sequential.py:147](../libs/langchain/langchain_classic/chains/sequential_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.utils.input.get_color_mapping`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.get_color_mapping

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Simple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `SimplePipeline`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `arun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `color`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `color_mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `copy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `correct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `difference`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `directly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `enumerate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `exist`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py

#### `feed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sequential.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
