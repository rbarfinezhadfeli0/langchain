# Keywords: libs/langchain/langchain_classic/base_memory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/base_memory.py`.

---

### Classs

#### `BaseMemory`

- **Type**: class
- **Description**: Abstract base class for memory in Chains.

Memory refers to state in Chains. Memory can be used to store information about
    past executions of a Chain and inject that information into the inputs of
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/base_memory.py:27](../libs/langchain/langchain_classic/base_memory_docs.md)
- **Methods**: `memory_variables`, `load_memory_variables`, `save_context`, `clear`

### Functions

#### `clear`

- **Type**: function
- **Description**: Clear memory contents.
- **Line**: 111
- **Reference**: [libs/langchain/langchain_classic/base_memory.py:111](../libs/langchain/langchain_classic/base_memory_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return key-value pairs given the text input to the chain.

Args:
    inputs: The inputs to the chain.

Returns:
    A dictionary of key-value pairs.
- **Line**: 69
- **Reference**: [libs/langchain/langchain_classic/base_memory.py:69](../libs/langchain/langchain_classic/base_memory_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: The string keys this memory class will add to chain inputs.
- **Line**: 65
- **Reference**: [libs/langchain/langchain_classic/base_memory.py:65](../libs/langchain/langchain_classic/base_memory_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save the context of this chain run to memory.

Args:
    inputs: The inputs to the chain.
    outputs: The outputs of the chain.
- **Line**: 91
- **Reference**: [libs/langchain/langchain_classic/base_memory.py:91](../libs/langchain/langchain_classic/base_memory_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.load.serializable.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.serializable.Serializable

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `SimpleMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `abstractions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `aclear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `aload_memory_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `asave_context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `coherently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `conversational`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `conversations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `executions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py

#### `future`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/base_memory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
