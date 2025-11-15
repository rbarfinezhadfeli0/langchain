# Keywords: libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py`.

---

### Classs

#### `__ModuleName__VectorStore`

- **Type**: class
- **Description**: __ModuleName__ vector store integration.

# TODO: Replace with relevant packages, env vars.
Setup:
    Install `__package_name__` and set environment variable `__MODULE_NAME___API_KEY`.

    ```bash
 
- **Line**: 25
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:25](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Methods**: `__init__`, `from_texts`, `embeddings`, `add_documents`, `delete`, `get_by_ids`, `_similarity_search_with_score_by_vector`, `similarity_search`, `similarity_search_with_score`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize with the given embedding function.

Args:
    embedding: embedding function to use.
- **Line**: 160
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:160](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `self`, `embedding`

#### `_similarity_search_with_score_by_vector`

- **Type**: function
- **Description**: Function: _similarity_search_with_score_by_vector
- **Line**: 285
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:285](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `self`, `embedding`, `k`, `filter`

#### `add_documents`

- **Type**: function
- **Description**: Add documents to the store.
- **Line**: 200
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:200](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `self`, `documents`, `ids`

#### `delete`

- **Type**: function
- **Description**: Function: delete
- **Line**: 245
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:245](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `self`, `ids`

#### `embeddings`

- **Type**: function
- **Description**: Function: embeddings
- **Line**: 197
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:197](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `self`

#### `from_texts`

- **Type**: function
- **Description**: Function: from_texts
- **Line**: 170
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:170](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `cls`, `texts`, `embedding`, `metadatas`

#### `get_by_ids`

- **Type**: function
- **Description**: Get documents by their ids.

Args:
    ids: The ids of the documents to get.

Returns:
    A list of Document objects.
- **Line**: 256
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:256](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: 

#### `similarity_search`

- **Type**: function
- **Description**: Function: similarity_search
- **Line**: 328
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:328](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `self`, `query`, `k`

#### `similarity_search_with_score`

- **Type**: function
- **Description**: Function: similarity_search_with_score
- **Line**: 349
- **Reference**: [libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py:349](../libs/cli/langchain_cli/integration_template/integration_template/vectorstores_docs.md)
- **Arguments**: `self`, `query`, `k`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `langchain_core.vectorstores.utils._cosine_similarity`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.utils._cosine_similarity

### Identifiers

#### `ADDITIONAL`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Assign`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `BELOW`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Connection`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Fill`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `METHODS`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `NOTE`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `OPTIONAL`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Populate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Replace`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `SEARCH`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Score`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Setup`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `TODOs`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Tuple`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `__module_name__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `__package_name__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `_cosine_similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py

#### `_database`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/integration_template/integration_template/vectorstores.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
