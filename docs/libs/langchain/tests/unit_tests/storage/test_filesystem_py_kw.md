# Keywords: libs/langchain/tests/unit_tests/storage/test_filesystem.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/storage/test_filesystem.py`.

---

### Functions

#### `file_store`

- **Type**: function
- **Description**: Function: file_store
- **Line**: 12
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:12](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: 

#### `test_catches_forbidden_keys`

- **Type**: function
- **Description**: Test that forbidden keys raise exceptions.

Make sure we raise exception on keys that are not allowed; e.g., absolute path.
- **Line**: 135
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:135](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: `file_store`

#### `test_mdelete`

- **Type**: function
- **Description**: Function: test_mdelete
- **Line**: 85
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:85](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: `file_store`

#### `test_mget_update_atime`

- **Type**: function
- **Description**: Function: test_mget_update_atime
- **Line**: 62
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:62](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: 

#### `test_mset_and_mget`

- **Type**: function
- **Description**: Function: test_mset_and_mget
- **Line**: 20
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:20](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: `file_store`

#### `test_mset_chmod`

- **Type**: function
- **Description**: Function: test_mset_chmod
- **Line**: 36
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:36](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: `chmod_dir_s`, `chmod_file_s`

#### `test_set_invalid_key`

- **Type**: function
- **Description**: Test that an exception is raised when an invalid key is set.
- **Line**: 100
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:100](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: `file_store`

#### `test_set_key_and_verify_content`

- **Type**: function
- **Description**: Test that the content of the file is the same as the value set.
- **Line**: 109
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:109](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: `file_store`

#### `test_yield_keys`

- **Type**: function
- **Description**: Function: test_yield_keys
- **Line**: 122
- **Reference**: [libs/langchain/tests/unit_tests/storage/test_filesystem.py:122](../libs/langchain/tests/unit_tests/storage/test_filesystem_docs.md)
- **Arguments**: `file_store`

### Imports

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `langchain_classic.storage.file_system.LocalFileStore`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.storage.file_system.LocalFileStore

#### `langchain_core.stores.InvalidKeyException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.stores.InvalidKeyException

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tempfile`

- **Type**: import
- **Description**: Imported module or function: tempfile

### Identifiers

#### `Assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `InvalidKeyException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `LocalFileStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `TemporaryDirectory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `_get_full_path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `absolute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `atime1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `atime2`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `bits`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `chmod_dir`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `chmod_dir_s`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `chmod_file`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `chmod_file_s`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `crying`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `deleted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `deletion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `dir_path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `directory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `exists`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `expected_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `file_path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py

#### `file_system`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/storage/test_filesystem.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
