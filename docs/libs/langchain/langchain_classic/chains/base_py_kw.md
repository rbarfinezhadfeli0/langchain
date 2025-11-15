# Keywords: libs/langchain/langchain_classic/chains/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/base.py`.

---

### Classs

#### `Chain`

- **Type**: class
- **Description**: Abstract base class for creating structured sequences of calls to components.

Chains should be used to encode a sequence of calls to components like
models, document retrievers, other chains, etc., a
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:52](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Methods**: `get_input_schema`, `get_output_schema`, `invoke`, `_chain_type`, `raise_callback_manager_deprecation`, `set_verbose`, `input_keys`, `output_keys`, `_validate_inputs`, `_validate_outputs`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Execute the chain.

Args:
    inputs: Dictionary of inputs, or single input if chain expects
        only one param. Should contain all inputs specified in
        `Chain.input_keys` except for inputs
- **Line**: 369
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:369](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`, `inputs`, `return_only_outputs`, `callbacks`

#### `_call`

- **Type**: function
- **Description**: Execute the chain.

This is a private method that is not user-facing. It is only called within
    `Chain.__call__`, which is the user-facing wrapper method that handles
    callbacks configuration an
- **Line**: 318
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:318](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 241
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:241](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`

#### `_get_verbosity`

- **Type**: function
- **Description**: Function: _get_verbosity
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:46](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: 

#### `_run_output_key`

- **Type**: function
- **Description**: Function: _run_output_key
- **Line**: 570
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:570](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`

#### `_validate_inputs`

- **Type**: function
- **Description**: Check that all inputs are present.
- **Line**: 289
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:289](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`, `inputs`

#### `_validate_outputs`

- **Type**: function
- **Description**: Function: _validate_outputs
- **Line**: 311
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:311](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`, `outputs`

#### `apply`

- **Type**: function
- **Description**: Call the chain on all inputs in the list.
- **Line**: 800
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:800](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`, `input_list`, `callbacks`

#### `dict`

- **Type**: function
- **Description**: Dictionary representation of chain.

Expects `Chain._chain_type` property to be implemented and for memory to be
    null.

Args:
    **kwargs: Keyword arguments passed to default `pydantic.BaseModel.
- **Line**: 735
- **Reference**: [libs/langchain/langchain_classic/chains/base.py:735](../libs/langchain/langchain_classic/chains/base_docs.md)
- **Arguments**: `self`

### Imports

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `builtins`

- **Type**: import
- **Description**: Imported module or function: builtins

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Boise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `ChainInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `ChainOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Composable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `DEPRECATED`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `DeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Expects`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Idaho`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Observable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
