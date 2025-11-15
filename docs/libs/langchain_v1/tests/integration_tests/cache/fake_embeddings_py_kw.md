# Keywords: libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py`.

---

### Classs

#### `AngularTwoDimensionalEmbeddings`

- **Type**: class
- **Description**: From angles (as strings in units of pi) to unit embedding vectors on a circle.
- **Line**: 68
- **Reference**: [libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py:68](../libs/langchain_v1/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Methods**: `embed_documents`, `embed_query`

#### `ConsistentFakeEmbeddings`

- **Type**: class
- **Description**: Consistent fake embeddings.

Fake embeddings which remember all the texts seen so far to return consistent
vectors for the same texts.
- **Line**: 36
- **Reference**: [libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py:36](../libs/langchain_v1/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Methods**: `__init__`, `embed_documents`, `embed_query`

#### `FakeEmbeddings`

- **Type**: class
- **Description**: Fake embeddings functionality for testing.
- **Line**: 10
- **Reference**: [libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py:10](../libs/langchain_v1/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Methods**: `embed_documents`, `embed_query`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 43
- **Reference**: [libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py:43](../libs/langchain_v1/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Arguments**: `self`, `dimensionality`

#### `embed_documents`

- **Type**: function
- **Description**: Make a list of texts into a list of embedding vectors.
- **Line**: 71
- **Reference**: [libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py:71](../libs/langchain_v1/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Convert input text to a 'vector' (list of floats).

If the text is a number, use it as the angle for the
unit vector in units of pi.
Any other input text becomes the singular result [0, 0] !
- **Line**: 75
- **Reference**: [libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py:75](../libs/langchain_v1/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `math`

- **Type**: import
- **Description**: Imported module or function: math

### Identifiers

#### `Assume`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `From`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `aembed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `aembed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `angle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `angles`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `attention`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `becomes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `circle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `constant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `dimensionality`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `encode`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `fake_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `floats`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `functionality`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `identical`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `index`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `just`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `known_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `other`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `out_vectors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py

#### `paid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/cache/fake_embeddings.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
