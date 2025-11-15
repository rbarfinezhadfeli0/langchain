# Keywords: libs/core/langchain_core/example_selectors/semantic_similarity.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/example_selectors/semantic_similarity.py`.

---

### Classs

#### `MaxMarginalRelevanceExampleSelector`

- **Type**: class
- **Description**: Select examples based on Max Marginal Relevance.

This was shown to improve performance in this paper:
https://arxiv.org/pdf/2211.13892.pdf
- **Line**: 225
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:225](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Methods**: `select_examples`, `from_examples`

#### `SemanticSimilarityExampleSelector`

- **Type**: class
- **Description**: Select examples based on semantic similarity.
- **Line**: 97
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:97](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Methods**: `select_examples`, `from_examples`

#### `_VectorStoreExampleSelector`

- **Type**: class
- **Description**: Example selector that selects examples based on SemanticSimilarity.
- **Line**: 31
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:31](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Methods**: `_example_to_text`, `_documents_to_examples`, `add_example`

### Functions

#### `_documents_to_examples`

- **Type**: function
- **Description**: Function: _documents_to_examples
- **Line**: 57
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:57](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Arguments**: `self`, `documents`

#### `_example_to_text`

- **Type**: function
- **Description**: Function: _example_to_text
- **Line**: 52
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:52](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Arguments**: `example`, `input_keys`

#### `add_example`

- **Type**: function
- **Description**: Add a new example to vectorstore.

Args:
    example: A dictionary with keys as input variables
        and values as their values.

Returns:
    The ID of the added example.
- **Line**: 66
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:66](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Arguments**: `self`, `example`

#### `from_examples`

- **Type**: function
- **Description**: Create k-shot example selector using example list and embeddings.

Reshuffles examples dynamically based on Max Marginal Relevance.

Args:
    examples: List of examples to use in the prompt.
    embe
- **Line**: 268
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:268](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Arguments**: `cls`, `examples`, `embeddings`, `vectorstore_cls`, `k`, `input_keys`, `fetch_k`, `example_keys`, `vectorstore_kwargs`

#### `select_examples`

- **Type**: function
- **Description**: Select examples based on Max Marginal Relevance.

Args:
    input_variables: The input variables to use for search.

Returns:
    The selected examples.
- **Line**: 235
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:235](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Arguments**: `self`, `input_variables`

#### `sorted_values`

- **Type**: function
- **Description**: Return a list of values in dict sorted by key.

Args:
    values: A dictionary with keys as input variables
        and values as their values.

Returns:
    A list of values in dict sorted by key.
- **Line**: 18
- **Reference**: [libs/core/langchain_core/example_selectors/semantic_similarity.py:18](../libs/core/langchain_core/example_selectors/semantic_similarity_docs.md)
- **Arguments**: `values`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.example_selectors.base.BaseExampleSelector`

- **Type**: import
- **Description**: Imported module or function: langchain_core.example_selectors.base.BaseExampleSelector

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `BaseExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `ExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `FAISS`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Marginal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Relevance`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Reshuffles`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `Select`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `SemanticSimilarity`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `aadd_example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `aadd_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `add_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `afrom_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `afrom_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `algorithm`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `amax_marginal_relevance_search`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `arxiv`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `aselect_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `asimilarity_search`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `backed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/semantic_similarity.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
