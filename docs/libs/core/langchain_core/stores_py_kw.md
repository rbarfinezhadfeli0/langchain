# Keywords: libs/core/langchain_core/stores.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/stores.py`.

---

### Classs

#### `BaseStore`

- **Type**: class
- **Description**: Abstract interface for a key-value store.

This is an interface that's meant to abstract away the details of
different key-value stores. It provides a simple interface for
getting, setting, and deleti
- **Line**: 26
- **Reference**: [libs/core/langchain_core/stores.py:26](../libs/core/langchain_core/stores_docs.md)
- **Methods**: `mget`, `mset`, `mdelete`, `yield_keys`

#### `InMemoryBaseStore`

- **Type**: class
- **Description**: In-memory implementation of the BaseStore using a dictionary.
- **Line**: 174
- **Reference**: [libs/core/langchain_core/stores.py:174](../libs/core/langchain_core/stores_docs.md)
- **Methods**: `__init__`, `mget`, `mset`, `mdelete`, `yield_keys`

#### `InMemoryByteStore`

- **Type**: class
- **Description**: In-memory store for bytes.

Attributes:
    store: The underlying dictionary that stores the key-value pairs.

Examples:
    ```python
    from langchain.storage import InMemoryByteStore

    store = 
- **Line**: 265
- **Reference**: [libs/core/langchain_core/stores.py:265](../libs/core/langchain_core/stores_docs.md)
- **Methods**: 

#### `InMemoryStore`

- **Type**: class
- **Description**: In-memory store for any type of data.

Attributes:
    store: The underlying dictionary that stores the key-value pairs.

Examples:
    ```python
    from langchain.storage import InMemoryStore

    s
- **Line**: 242
- **Reference**: [libs/core/langchain_core/stores.py:242](../libs/core/langchain_core/stores_docs.md)
- **Methods**: 

#### `InvalidKeyException`

- **Type**: class
- **Description**: Raised when a key is invalid; e.g., uses incorrect characters.
- **Line**: 288
- **Reference**: [libs/core/langchain_core/stores.py:288](../libs/core/langchain_core/stores_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize an empty store.
- **Line**: 177
- **Reference**: [libs/core/langchain_core/stores.py:177](../libs/core/langchain_core/stores_docs.md)
- **Arguments**: `self`

#### `mdelete`

- **Type**: function
- **Description**: Function: mdelete
- **Line**: 199
- **Reference**: [libs/core/langchain_core/stores.py:199](../libs/core/langchain_core/stores_docs.md)
- **Arguments**: `self`, `keys`

#### `mget`

- **Type**: function
- **Description**: Function: mget
- **Line**: 182
- **Reference**: [libs/core/langchain_core/stores.py:182](../libs/core/langchain_core/stores_docs.md)
- **Arguments**: `self`, `keys`

#### `mset`

- **Type**: function
- **Description**: Function: mset
- **Line**: 190
- **Reference**: [libs/core/langchain_core/stores.py:190](../libs/core/langchain_core/stores_docs.md)
- **Arguments**: `self`, `key_value_pairs`

#### `yield_keys`

- **Type**: function
- **Description**: Get an iterator over keys that match the given prefix.

Args:
    prefix: The prefix to match.

Yields:
    The keys that match the given prefix.
- **Line**: 208
- **Reference**: [libs/core/langchain_core/stores.py:208](../libs/core/langchain_core/stores_docs.md)
- **Arguments**: `self`, `prefix`

### Imports

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.exceptions.LangChainException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.LangChainException

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Generic`

- **Type**: import
- **Description**: Imported module or function: typing.Generic

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `ByteStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `LangChainException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `MyInMemoryStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Raised`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Store`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `amdelete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `amget`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `amset`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `associated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `away`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `ayield_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `batches`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `bytes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `caching`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `conform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `contexts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `corresponding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/stores.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
