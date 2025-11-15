# Keywords: libs/langchain/langchain_classic/indexes/_sql_record_manager.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/indexes/_sql_record_manager.py`.

---

### Classs

#### `SQLRecordManager`

- **Type**: class
- **Description**: A SQL Alchemy based implementation of the record manager.
- **Line**: 85
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:85](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Methods**: `__init__`, `create_schema`, `_make_session`, `get_time`, `update`, `exists`, `list_keys`, `delete_keys`

#### `UpsertionRecord`

- **Type**: class
- **Description**: Table used to keep track of when a key was last updated.
- **Line**: 53
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:53](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the SQLRecordManager.

This class serves as a manager persistence layer that uses an SQL
backend to track upserted records. You should specify either a `db_url`
to create an engine or provi
- **Line**: 88
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:88](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Arguments**: `self`, `namespace`

#### `_make_session`

- **Type**: function
- **Description**: Create a session and close it after use.
- **Line**: 166
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:166](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Arguments**: `self`

#### `create_schema`

- **Type**: function
- **Description**: Create the database schema.
- **Line**: 148
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:148](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Arguments**: `self`

#### `delete_keys`

- **Type**: function
- **Description**: Delete records from the SQLite database.
- **Line**: 506
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:506](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Arguments**: `self`, `keys`

#### `exists`

- **Type**: function
- **Description**: Check if the given keys exist in the SQLite database.
- **Line**: 417
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:417](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Arguments**: `self`, `keys`

#### `get_time`

- **Type**: function
- **Description**: Get the current server time as a timestamp.

Please note it's critical that time is obtained from the server since
we want a monotonic clock.
- **Line**: 188
- **Reference**: [libs/langchain/langchain_classic/indexes/_sql_record_manager.py:188](../libs/langchain/langchain_classic/indexes/_sql_record_manager_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.AsyncGenerator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncGenerator

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `decimal`

- **Type**: import
- **Description**: Imported module or function: decimal

### Identifiers

#### `ATTENTION`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Alchemy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `AsyncEngine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `AsyncGenerator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `AsyncSession`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Collection`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Column`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Decimal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Driver`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `EPOCH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `EXTRACT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Engine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `FROM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Float`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Getting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Index`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Insert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `January`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Julian`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `PgInsertType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Prior`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `RecordManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `SELECT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py

#### `SQLAlchemy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/indexes/_sql_record_manager.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
