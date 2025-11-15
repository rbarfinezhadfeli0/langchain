# Keywords: libs/core/langchain_core/caches.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/caches.py`.

---

### Classs

#### `BaseCache`

- **Type**: class
- **Description**: Interface for a caching layer for LLMs and Chat models.

The cache interface consists of the following methods:

- lookup: Look up a value based on a prompt and `llm_string`.
- update: Update the cach
- **Line**: 31
- **Reference**: [libs/core/langchain_core/caches.py:31](../libs/core/langchain_core/caches_docs.md)
- **Methods**: `lookup`, `update`, `clear`

#### `InMemoryCache`

- **Type**: class
- **Description**: Cache that stores things in memory.
- **Line**: 149
- **Reference**: [libs/core/langchain_core/caches.py:149](../libs/core/langchain_core/caches_docs.md)
- **Methods**: `__init__`, `lookup`, `update`, `clear`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize with empty cache.

Args:
    maxsize: The maximum number of items to store in the cache.
        If `None`, the cache has no maximum size.
        If the cache exceeds the maximum size, the
- **Line**: 152
- **Reference**: [libs/core/langchain_core/caches.py:152](../libs/core/langchain_core/caches_docs.md)
- **Arguments**: `self`

#### `clear`

- **Type**: function
- **Description**: Clear cache.
- **Line**: 199
- **Reference**: [libs/core/langchain_core/caches.py:199](../libs/core/langchain_core/caches_docs.md)
- **Arguments**: `self`

#### `lookup`

- **Type**: function
- **Description**: Look up based on `prompt` and `llm_string`.

Args:
    prompt: A string representation of the prompt.
        In the case of a chat model, the prompt is a non-trivial
        serialization of the prom
- **Line**: 169
- **Reference**: [libs/core/langchain_core/caches.py:169](../libs/core/langchain_core/caches_docs.md)
- **Arguments**: `self`, `prompt`, `llm_string`

#### `update`

- **Type**: function
- **Description**: Update cache based on `prompt` and `llm_string`.

Args:
    prompt: A string representation of the prompt.
        In the case of a chat model, the prompt is a non-trivial
        serialization of the
- **Line**: 183
- **Reference**: [libs/core/langchain_core/caches.py:183](../libs/core/langchain_core/caches_docs.md)
- **Arguments**: `self`, `prompt`, `llm_string`, `return_val`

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

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Beta`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Cache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Distinct`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Look`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `_cache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `_maxsize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `aclear`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `alookup`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `application`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `appropriate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `aupdate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `beta`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `cache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `cached`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `caching`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `capture`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/caches.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
