# Keywords: libs/langchain/langchain_classic/chains/router/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/router/base.py`.

---

### Classs

#### `MultiRouteChain`

- **Type**: class
- **Description**: Use a single chain to route an input to one of multiple candidate chains.
- **Line**: 66
- **Reference**: [libs/langchain/langchain_classic/chains/router/base.py:66](../libs/langchain/langchain_classic/chains/router/base_docs.md)
- **Methods**: `input_keys`, `output_keys`, `_call`

#### `Route`

- **Type**: class
- **Description**: A route to a destination chain.
- **Line**: 20
- **Reference**: [libs/langchain/langchain_classic/chains/router/base.py:20](../libs/langchain/langchain_classic/chains/router/base_docs.md)
- **Methods**: 

#### `RouterChain`

- **Type**: class
- **Description**: Chain that outputs the name of a destination chain and the inputs to it.
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/chains/router/base.py:27](../libs/langchain/langchain_classic/chains/router/base_docs.md)
- **Methods**: `output_keys`, `route`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 93
- **Reference**: [libs/langchain/langchain_classic/chains/router/base.py:93](../libs/langchain/langchain_classic/chains/router/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `input_keys`

- **Type**: function
- **Description**: Will be whatever keys the router chain prompt expects.
- **Line**: 84
- **Reference**: [libs/langchain/langchain_classic/chains/router/base.py:84](../libs/langchain/langchain_classic/chains/router/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Will always return text key.
- **Line**: 89
- **Reference**: [libs/langchain/langchain_classic/chains/router/base.py:89](../libs/langchain/langchain_classic/chains/router/base_docs.md)
- **Arguments**: `self`

#### `route`

- **Type**: function
- **Description**: Route inputs to a destination chain.

Args:
    inputs: inputs to the chain
    callbacks: callbacks to use for the chain

Returns:
    a Route object
- **Line**: 35
- **Reference**: [libs/langchain/langchain_classic/chains/router/base.py:35](../libs/langchain/langchain_classic/chains/router/base_docs.md)
- **Arguments**: `self`, `inputs`, `callbacks`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.NamedTuple`

- **Type**: import
- **Description**: Imported module or function: typing.NamedTuple

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `NamedTuple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `aroute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `candidate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `default_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `destination`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `destination_chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `expects`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `forbid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `get_child`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `get_noop_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
