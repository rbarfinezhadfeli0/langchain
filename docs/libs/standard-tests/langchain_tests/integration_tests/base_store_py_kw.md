# Keywords: libs/standard-tests/langchain_tests/integration_tests/base_store.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/langchain_tests/integration_tests/base_store.py`.

---

### Classs

#### `BaseStoreAsyncTests`

- **Type**: class
- **Description**: Test suite for checking the key-value API of a `BaseStore`.

This test suite verifies the basic key-value API of a `BaseStore`.

The test suite is designed for synchronous key-value stores.

Implement
- **Line**: 165
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:165](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Methods**: `three_values`

#### `BaseStoreSyncTests`

- **Type**: class
- **Description**: Test suite for checking the key-value API of a `BaseStore`.

This test suite verifies the basic key-value API of a `BaseStore`.

The test suite is designed for synchronous key-value stores.

Implement
- **Line**: 19
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:19](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Methods**: `kv_store`, `three_values`, `test_three_values`, `test_kv_store_is_empty`, `test_set_and_get_values`, `test_store_still_empty`, `test_delete_values`, `test_delete_bulk_values`, `test_delete_missing_keys`, `test_set_values_is_idempotent`

### Functions

#### `kv_store`

- **Type**: function
- **Description**: Get the key-value store class to test.

The returned key-value store should be EMPTY.
- **Line**: 32
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:32](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`

#### `test_delete_bulk_values`

- **Type**: function
- **Description**: Test that we can delete several values at once.
- **Line**: 89
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:89](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`, `three_values`

#### `test_delete_missing_keys`

- **Type**: function
- **Description**: Deleting missing keys should not raise an exception.
- **Line**: 101
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:101](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`

#### `test_delete_values`

- **Type**: function
- **Description**: Test deleting values from the key-value store.
- **Line**: 76
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:76](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`, `three_values`

#### `test_get_can_get_same_value`

- **Type**: function
- **Description**: Test that the same value can be retrieved multiple times.
- **Line**: 119
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:119](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`, `three_values`

#### `test_kv_store_is_empty`

- **Type**: function
- **Description**: Test that the key-value store is empty.
- **Line**: 48
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:48](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`

#### `test_overwrite_values_by_key`

- **Type**: function
- **Description**: Test that we can overwrite values by key using mset.
- **Line**: 131
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:131](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`, `three_values`

#### `test_set_and_get_values`

- **Type**: function
- **Description**: Test setting and getting values in the key-value store.
- **Line**: 53
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:53](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`, `three_values`

#### `test_set_values_is_idempotent`

- **Type**: function
- **Description**: Setting values by key should be idempotent.
- **Line**: 106
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:106](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`, `three_values`

#### `test_store_still_empty`

- **Type**: function
- **Description**: Test that the store is still empty.

This test should follow a test that sets values.

This just verifies that the fixture is set up properly to be empty
after each test.
- **Line**: 65
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:65](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`

#### `test_three_values`

- **Type**: function
- **Description**: Test that the fixture provides three values.
- **Line**: 43
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:43](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `three_values`

#### `test_yield_keys`

- **Type**: function
- **Description**: Test that we can yield keys from the store.
- **Line**: 148
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:148](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`, `kv_store`, `three_values`

#### `three_values`

- **Type**: function
- **Description**: Three example values that will be used in the tests.
- **Line**: 186
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/base_store.py:186](../libs/standard-tests/langchain_tests/integration_tests/base_store_docs.md)
- **Arguments**: `self`

### Imports

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.AsyncGenerator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncGenerator

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `langchain_core.stores.BaseStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.stores.BaseStore

#### `langchain_tests.base.BaseStandardTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.base.BaseStandardTests

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Generic`

- **Type**: import
- **Description**: Imported module or function: typing.Generic

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

### Identifiers

#### `AsyncGenerator`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `BaseStandardTests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `BaseStore`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Deleting`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `EMPTY`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Implementers`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Setting`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Standard`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `Three`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `_buzz`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `abstraction`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `abstractions`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `amdelete`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `amget`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `amset`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `ayield_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `buzz`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `checking`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `delete`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `deleting`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `designed`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `duplicates`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `externally`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `fixture`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `follow`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/base_store.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
