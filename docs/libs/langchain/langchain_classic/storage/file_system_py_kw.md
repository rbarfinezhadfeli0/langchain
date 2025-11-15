# Keywords: libs/langchain/langchain_classic/storage/file_system.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/storage/file_system.py`.

---

### Classs

#### `LocalFileStore`

- **Type**: class
- **Description**: `BaseStore` interface that works on the local file system.

Examples:
    Create a `LocalFileStore` instance and perform operations on it:

    ```python
    from langchain_classic.storage import Loca
- **Line**: 12
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:12](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Methods**: `__init__`, `_get_full_path`, `_mkdir_for_store`, `mget`, `mset`, `mdelete`, `yield_keys`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Implement the `BaseStore` interface for the local file system.

Args:
    root_path: The root path of the file store. All keys are interpreted as
        paths relative to this root.
    chmod_file: S
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:39](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Arguments**: `self`, `root_path`

#### `_get_full_path`

- **Type**: function
- **Description**: Get the full path for a given key relative to the root path.

Args:
    key: The key relative to the root path.

Returns:
    The full path for the given key.
- **Line**: 65
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:65](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Arguments**: `self`, `key`

#### `_mkdir_for_store`

- **Type**: function
- **Description**: Makes a store directory path (including parents) with specified permissions.

This is needed because `Path.mkdir()` is restricted by the current `umask`,
whereas the explicit `os.chmod()` used here is
- **Line**: 89
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:89](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Arguments**: `self`, `dir_path`

#### `mdelete`

- **Type**: function
- **Description**: Delete the given keys and their associated values.

Args:
    keys: A sequence of keys to delete.
- **Line**: 140
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:140](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Arguments**: `self`, `keys`

#### `mget`

- **Type**: function
- **Description**: Get the values associated with the given keys.

Args:
    keys: A sequence of keys.

Returns:
    A sequence of optional values associated with the keys.
    If a key is not found, the corresponding v
- **Line**: 104
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:104](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Arguments**: `self`, `keys`

#### `mset`

- **Type**: function
- **Description**: Set the values for the given keys.

Args:
    key_value_pairs: A sequence of key-value pairs.
- **Line**: 127
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:127](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Arguments**: `self`, `key_value_pairs`

#### `yield_keys`

- **Type**: function
- **Description**: Get an iterator over keys that match the given prefix.

Args:
    prefix: The prefix to match.

Yields:
    Keys that match the given prefix.
- **Line**: 151
- **Reference**: [libs/langchain/langchain_classic/storage/file_system.py:151](../libs/langchain/langchain_classic/storage/file_system_docs.md)
- **Arguments**: `self`, `prefix`

### Imports

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.storage.exceptions.InvalidKeyException`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.storage.exceptions.InvalidKeyException

#### `langchain_core.stores.ByteStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.stores.ByteStore

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `time`

- **Type**: import
- **Description**: Imported module or function: time

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `BaseStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `ByteStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Implement`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `InvalidKeyException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Makes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Sets`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Updates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `absolute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `associated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `bytes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `chmod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `chmod_dir`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `chmod_file`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `common_path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `commonpath`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `corresponding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `created`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `delete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `dir_path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `directory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `dirs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py

#### `disabled`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/storage/file_system.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
