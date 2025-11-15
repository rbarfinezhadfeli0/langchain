# Keywords: libs/core/tests/unit_tests/example_selectors/test_similarity.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/example_selectors/test_similarity.py`.

---

### Classs

#### `DummyVectorStore`

- **Type**: class
- **Description**: Class definition: DummyVectorStore
- **Line**: 15
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:15](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Methods**: `__init__`, `embeddings`, `add_texts`, `similarity_search`, `max_marginal_relevance_search`, `from_texts`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 16
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:16](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: `self`, `init_arg`

#### `add_texts`

- **Type**: function
- **Description**: Function: add_texts
- **Line**: 27
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:27](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`

#### `embeddings`

- **Type**: function
- **Description**: Function: embeddings
- **Line**: 23
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:23](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: `self`

#### `from_texts`

- **Type**: function
- **Description**: Function: from_texts
- **Line**: 65
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:65](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: `cls`, `texts`, `embedding`, `metadatas`

#### `max_marginal_relevance_search`

- **Type**: function
- **Description**: Function: max_marginal_relevance_search
- **Line**: 49
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:49](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: `self`, `query`, `k`, `fetch_k`, `lambda_mult`

#### `similarity_search`

- **Type**: function
- **Description**: Function: similarity_search
- **Line**: 39
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:39](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: `self`, `query`, `k`

#### `test_add_example`

- **Type**: function
- **Description**: Function: test_add_example
- **Line**: 78
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:78](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: 

#### `test_from_examples`

- **Type**: function
- **Description**: Function: test_from_examples
- **Line**: 116
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:116](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: 

#### `test_mmr_from_examples`

- **Type**: function
- **Description**: Function: test_mmr_from_examples
- **Line**: 194
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:194](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: 

#### `test_mmr_select_examples`

- **Type**: function
- **Description**: Function: test_mmr_select_examples
- **Line**: 168
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:168](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: 

#### `test_select_examples`

- **Type**: function
- **Description**: Function: test_select_examples
- **Line**: 98
- **Reference**: [libs/core/tests/unit_tests/example_selectors/test_similarity.py:98](../libs/core/tests/unit_tests/example_selectors/test_similarity_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.embeddings.FakeEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.FakeEmbeddings

#### `langchain_core.example_selectors.MaxMarginalRelevanceExampleSelector`

- **Type**: import
- **Description**: Imported module or function: langchain_core.example_selectors.MaxMarginalRelevanceExampleSelector

#### `langchain_core.example_selectors.SemanticSimilarityExampleSelector`

- **Type**: import
- **Description**: Imported module or function: langchain_core.example_selectors.SemanticSimilarityExampleSelector

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `FakeEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `MaxMarginalRelevanceExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `SemanticSimilarityExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `_embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `aadd_example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `add_example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `afrom_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `aselect_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `bar2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `bar3`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `dummy_id`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `example_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `example_selectors`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `extend`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `fetch_k`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `foo2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `foo3`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `from_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `init_arg`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `input_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `lambda_mult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `metadatas`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `other`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `page_content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py

#### `query`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/example_selectors/test_similarity.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
