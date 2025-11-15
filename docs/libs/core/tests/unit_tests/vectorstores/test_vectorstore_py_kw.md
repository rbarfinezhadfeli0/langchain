# Keywords: libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/vectorstores/test_vectorstore.py`.

---

### Classs

#### `CustomAddDocumentsVectorstore`

- **Type**: class
- **Description**: A VectorStore that only implements add documents.
- **Line**: 74
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:74](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Methods**: `__init__`, `add_documents`, `get_by_ids`, `from_texts`, `similarity_search`

#### `CustomAddTextsVectorstore`

- **Type**: class
- **Description**: A VectorStore that only implements add texts.
- **Line**: 23
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:23](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Methods**: `__init__`, `add_texts`, `get_by_ids`, `from_texts`, `similarity_search`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 77
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:77](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `self`

#### `add_documents`

- **Type**: function
- **Description**: Function: add_documents
- **Line**: 81
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:81](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `self`, `documents`

#### `add_texts`

- **Type**: function
- **Description**: Function: add_texts
- **Line**: 30
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:30](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`, `ids`

#### `from_texts`

- **Type**: function
- **Description**: Function: from_texts
- **Line**: 103
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:103](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `cls`, `texts`, `embedding`, `metadatas`

#### `get_by_ids`

- **Type**: function
- **Description**: Function: get_by_ids
- **Line**: 98
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:98](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: 

#### `similarity_search`

- **Type**: function
- **Description**: Function: similarity_search
- **Line**: 114
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:114](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `self`, `query`, `k`

#### `test_default_add_documents`

- **Type**: function
- **Description**: Test default implementation of add_documents.

Test that we can implement the upsert method of the CustomVectorStore
class without violating the Liskov Substitution Principle.
- **Line**: 123
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:123](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `vs_class`

#### `test_default_add_texts`

- **Type**: function
- **Description**: Function: test_default_add_texts
- **Line**: 154
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:154](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `vs_class`

#### `test_default_from_documents`

- **Type**: function
- **Description**: Function: test_default_from_documents
- **Line**: 242
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_vectorstore.py:242](../libs/core/tests/unit_tests/vectorstores/test_vectorstore_docs.md)
- **Arguments**: `vs_class`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.embeddings.FakeEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.FakeEmbeddings

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

### Identifiers

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `CustomVectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `FakeEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Liskov`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Principle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Substitution`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `aadd_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `aadd_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `abstraction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `afrom_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `aget_by_ids`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `appropriate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `complement`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `delegation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `from_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `ids_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `ids_2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py

#### `ids_iter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_vectorstore.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
