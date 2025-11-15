# Keywords: libs/langchain/langchain_classic/memory/entity.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/entity.py`.

---

### Classs

#### `BaseEntityStore`

- **Type**: class
- **Description**: Abstract base class for Entity store.
- **Line**: 38
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:38](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Methods**: `get`, `set`, `delete`, `exists`, `clear`

#### `ConversationEntityMemory`

- **Type**: class
- **Description**: Entity extractor & summarizer memory.

Extracts named entities from the recent chat history and generates summaries.
With a swappable entity store, persisting entities across conversations.
Defaults t
- **Line**: 465
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:465](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Methods**: `buffer`, `memory_variables`, `load_memory_variables`, `save_context`, `clear`

#### `InMemoryEntityStore`

- **Type**: class
- **Description**: In-memory Entity store.
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:70](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Methods**: `get`, `set`, `delete`, `exists`, `clear`

#### `RedisEntityStore`

- **Type**: class
- **Description**: Redis-backed Entity store.

Entities get a TTL of 1 day by default, and
that TTL is extended by 3 days every time the entity is read back.
- **Line**: 219
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:219](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Methods**: `__init__`, `full_key_prefix`, `get`, `set`, `delete`, `exists`, `clear`

#### `SQLiteEntityStore`

- **Type**: class
- **Description**: SQLite-backed Entity store with safe query construction.
- **Line**: 343
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:343](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Methods**: `__init__`, `full_table_name`, `_execute_query`, `_create_table_if_not_exists`, `get`, `set`, `delete`, `exists`, `clear`

#### `UpstashRedisEntityStore`

- **Type**: class
- **Description**: Upstash Redis backed Entity store.

Entities get a TTL of 1 day by default, and
that TTL is extended by 3 days every time the entity is read back.
- **Line**: 104
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:104](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Methods**: `__init__`, `full_key_prefix`, `get`, `set`, `delete`, `exists`, `clear`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initializes the SQLiteEntityStore.

Args:
    session_id: Unique identifier for the session.
    db_file: Path to the SQLite database file.
    table_name: Name of the table to store entities.
    *ar
- **Line**: 354
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:354](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `self`, `session_id`, `db_file`, `table_name`

#### `_create_table_if_not_exists`

- **Type**: function
- **Description**: Creates the entity table if it doesn't exist, using safe quoting.
- **Line**: 402
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:402](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `self`

#### `_execute_query`

- **Type**: function
- **Description**: Executes a query with proper connection handling.
- **Line**: 397
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:397](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `self`, `query`, `params`

#### `batched`

- **Type**: function
- **Description**: Function: batched
- **Line**: 323
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:323](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `iterable`, `batch_size`

#### `buffer`

- **Type**: function
- **Description**: Access chat memory messages.
- **Line**: 493
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:493](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `self`

#### `clear`

- **Type**: function
- **Description**: Clear memory contents.
- **Line**: 607
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:607](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `self`

#### `delete`

- **Type**: function
- **Description**: Deletes a key-value pair, safely quoting the table name.
- **Line**: 434
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:434](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `self`, `key`

#### `exists`

- **Type**: function
- **Description**: Checks for the existence of a key, safely quoting the table name.
- **Line**: 440
- **Reference**: [libs/langchain/langchain_classic/memory/entity.py:440](../libs/langchain/langchain_classic/memory/entity_docs.md)
- **Arguments**: `self`, `key`

### Imports

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Authentication`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `CREATE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Checks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `ConnectionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Cursor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `DELETE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Deletes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `EXISTS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Entities`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Entity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Executes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Extracts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `FROM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Generates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `House`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `INSERT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `INTO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Initializes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Inserts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `Jane`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `LIMIT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/entity.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
