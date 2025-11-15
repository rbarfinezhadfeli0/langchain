# Keywords: libs/langchain/langchain_classic/chains/transform.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/transform.py`.

---

### Classs

#### `TransformChain`

- **Type**: class
- **Description**: Chain that transforms the chain output.

Example:
    ```python
    from langchain_classic.chains import TransformChain
    transform_chain = TransformChain(input_variables=["text"],
     output_varia
- **Line**: 20
- **Reference**: [libs/langchain/langchain_classic/chains/transform.py:20](../libs/langchain/langchain_classic/chains/transform_docs.md)
- **Methods**: `_log_once`, `input_keys`, `output_keys`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 60
- **Reference**: [libs/langchain/langchain_classic/chains/transform.py:60](../libs/langchain/langchain_classic/chains/transform_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_log_once`

- **Type**: function
- **Description**: Log a message once.
- **Line**: 45
- **Reference**: [libs/langchain/langchain_classic/chains/transform.py:45](../libs/langchain/langchain_classic/chains/transform_docs.md)
- **Arguments**: `msg`

#### `input_keys`

- **Type**: function
- **Description**: Expect input keys.
- **Line**: 50
- **Reference**: [libs/langchain/langchain_classic/chains/transform.py:50](../libs/langchain/langchain_classic/chains/transform_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return output keys.
- **Line**: 55
- **Reference**: [libs/langchain/langchain_classic/chains/transform.py:55](../libs/langchain/langchain_classic/chains/transform_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `functools`

- **Type**: import
- **Description**: Imported module or function: functools

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `alias`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `atransform`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `atransform_cb`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `coroutine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `entities`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `falling`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `func`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `input_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `logger`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `lru_cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `once`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `output_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/transform.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
