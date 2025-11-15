# Keywords: libs/langchain/tests/integration_tests/cache/fake_embeddings.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/integration_tests/cache/fake_embeddings.py`.

---

### Classs

#### `AngularTwoDimensionalEmbeddings`

- **Type**: class
- **Description**: From angles (as strings in units of pi) to unit embedding vectors on a circle.
- **Line**: 90
- **Reference**: [libs/langchain/tests/integration_tests/cache/fake_embeddings.py:90](../libs/langchain/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Methods**: `embed_documents`, `embed_query`

#### `ConsistentFakeEmbeddings`

- **Type**: class
- **Description**: Consistent fake embeddings.

Fake embeddings which remember all the texts seen so far to return consistent
vectors for the same texts.
- **Line**: 51
- **Reference**: [libs/langchain/tests/integration_tests/cache/fake_embeddings.py:51](../libs/langchain/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Methods**: `__init__`, `embed_documents`, `embed_query`

#### `FakeEmbeddings`

- **Type**: class
- **Description**: Fake embeddings functionality for testing.
- **Line**: 11
- **Reference**: [libs/langchain/tests/integration_tests/cache/fake_embeddings.py:11](../libs/langchain/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Methods**: `embed_documents`, `embed_query`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 58
- **Reference**: [libs/langchain/tests/integration_tests/cache/fake_embeddings.py:58](../libs/langchain/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Arguments**: `self`, `dimensionality`

#### `embed_documents`

- **Type**: function
- **Description**: Make a list of texts into a list of embedding vectors.
- **Line**: 93
- **Reference**: [libs/langchain/tests/integration_tests/cache/fake_embeddings.py:93](../libs/langchain/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Embed query text.

Convert input text to a 'vector' (list of floats).
If the text is a number, use it as the angle for the
unit vector in units of pi.
Any other input text becomes the singular result 
- **Line**: 98
- **Reference**: [libs/langchain/tests/integration_tests/cache/fake_embeddings.py:98](../libs/langchain/tests/integration_tests/cache/fake_embeddings_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `math`

- **Type**: import
- **Description**: Imported module or function: math

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Assume`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Embed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `From`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `Text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `aembed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `aembed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `angle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `angles`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `attention`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `becomes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `circle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `constant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `dimensionality`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `embed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `encode`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `fake_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `floats`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `functionality`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `identical`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `index`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `just`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py

#### `known_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/cache/fake_embeddings.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
