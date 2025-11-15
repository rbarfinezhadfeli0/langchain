# Keywords: libs/langchain/langchain_classic/memory/vectorstore.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/vectorstore.py`.

---

### Classs

#### `VectorStoreRetrieverMemory`

- **Type**: class
- **Description**: Vector Store Retriever Memory.

Store the conversation history in a vector store and retrieves the relevant
parts of past conversation based on the input.
- **Line**: 23
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:23](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Methods**: `memory_variables`, `_get_prompt_input_key`, `_documents_to_memory_variables`, `load_memory_variables`, `_form_documents`, `save_context`, `clear`

### Functions

#### `_documents_to_memory_variables`

- **Type**: function
- **Description**: Function: _documents_to_memory_variables
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:56](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Arguments**: `self`, `docs`

#### `_form_documents`

- **Type**: function
- **Description**: Format context from this conversation to buffer.
- **Line**: 87
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:87](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

#### `_get_prompt_input_key`

- **Type**: function
- **Description**: Get the input key for the prompt.
- **Line**: 50
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:50](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Arguments**: `self`, `inputs`

#### `clear`

- **Type**: function
- **Description**: Nothing to clear.
- **Line**: 118
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:118](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history buffer.
- **Line**: 67
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:67](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: The list of keys emitted from the load_memory_variables method.
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:46](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer.
- **Line**: 104
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore.py:104](../libs/langchain/langchain_classic/memory/vectorstore_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.base_memory.BaseMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.base_memory.BaseMemory

#### `langchain_classic.memory.utils.get_prompt_input_key`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.utils.get_prompt_input_key

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.vectorstores.VectorStoreRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStoreRetriever

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Nothing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Store`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Vector`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `VectorStoreRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `aadd_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `aclear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `add_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `aload_memory_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `asave_context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `backed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `base_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `buffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `connect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `constructing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `database`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py

#### `directly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
