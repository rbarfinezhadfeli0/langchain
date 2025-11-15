# Keywords: libs/core/langchain_core/embeddings/fake.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/embeddings/fake.py`.

---

### Classs

#### `DeterministicFakeEmbedding`

- **Type**: class
- **Description**: Deterministic fake embedding model for unit testing purposes.

This embedding model creates embeddings by sampling from a normal distribution
with a seed based on the hash of the text.

!!! danger "To
- **Line**: 70
- **Reference**: [libs/core/langchain_core/embeddings/fake.py:70](../libs/core/langchain_core/embeddings/fake_docs.md)
- **Methods**: `_get_embedding`, `_get_seed`, `embed_documents`, `embed_query`

#### `FakeEmbeddings`

- **Type**: class
- **Description**: Fake embedding model for unit testing purposes.

This embedding model creates embeddings by sampling from a normal distribution.

!!! danger "Toy model"
    Do not use this outside of testing, as it i
- **Line**: 16
- **Reference**: [libs/core/langchain_core/embeddings/fake.py:16](../libs/core/langchain_core/embeddings/fake_docs.md)
- **Methods**: `_get_embedding`, `embed_documents`, `embed_query`

### Functions

#### `_get_embedding`

- **Type**: function
- **Description**: Function: _get_embedding
- **Line**: 113
- **Reference**: [libs/core/langchain_core/embeddings/fake.py:113](../libs/core/langchain_core/embeddings/fake_docs.md)
- **Arguments**: `self`, `seed`

#### `_get_seed`

- **Type**: function
- **Description**: Get a seed for the random generator, using the hash of the text.
- **Line**: 119
- **Reference**: [libs/core/langchain_core/embeddings/fake.py:119](../libs/core/langchain_core/embeddings/fake_docs.md)
- **Arguments**: `text`

#### `embed_documents`

- **Type**: function
- **Description**: Function: embed_documents
- **Line**: 124
- **Reference**: [libs/core/langchain_core/embeddings/fake.py:124](../libs/core/langchain_core/embeddings/fake_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Function: embed_query
- **Line**: 128
- **Reference**: [libs/core/langchain_core/embeddings/fake.py:128](../libs/core/langchain_core/embeddings/fake_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `hashlib`

- **Type**: import
- **Description**: Imported module or function: hashlib

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Deterministic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Embed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `coordinates`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `creates`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `danger`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `default_rng`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `distribution`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `embed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `encode`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `first`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `hash`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `hexdigest`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `implementations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `input_text`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `input_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `life`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `meaning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `models`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `normal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `outside`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `purposes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py

#### `python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/embeddings/fake.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
