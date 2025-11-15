# Keywords: libs/standard-tests/langchain_tests/integration_tests/embeddings.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/langchain_tests/integration_tests/embeddings.py`.

---

### Classs

#### `EmbeddingsIntegrationTests`

- **Type**: class
- **Description**: Base class for embeddings integration tests.

Test subclasses must implement the `embeddings_class` property to specify the
embeddings model to be tested. You can also override the
`embedding_model_pa
- **Line**: 8
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/embeddings.py:8](../libs/standard-tests/langchain_tests/integration_tests/embeddings_docs.md)
- **Methods**: `test_embed_query`, `test_embed_documents`

### Functions

#### `test_embed_documents`

- **Type**: function
- **Description**: Test embedding a list of strings.

??? note "Troubleshooting"

    If this test fails, check that:

    1. The model will generate a list of lists of floats when calling
        `embed_documents` on a
- **Line**: 60
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/embeddings.py:60](../libs/standard-tests/langchain_tests/integration_tests/embeddings_docs.md)
- **Arguments**: `self`, `model`

#### `test_embed_query`

- **Type**: function
- **Description**: Test embedding a string query.

??? note "Troubleshooting"

    If this test fails, check that:

    1. The model will generate a list of floats when calling `.embed_query`
        on a string.
    2.
- **Line**: 39
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/embeddings.py:39](../libs/standard-tests/langchain_tests/integration_tests/embeddings_docs.md)
- **Arguments**: `self`, `model`

### Imports

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_tests.unit_tests.embeddings.EmbeddingsTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.unit_tests.embeddings.EmbeddingsTests

### Identifiers

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `EmbeddingsTests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `Integration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `MyEmbeddingsModel`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `TestMyEmbeddingsModelIntegration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `Troubleshooting`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `aembed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `aembed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embedding_1`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embedding_2`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embedding_model_params`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `embeddings_class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `fails`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `floats`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `generate`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `here`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `implement`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `include`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `individual`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `initialization`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `integration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `integration_tests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/embeddings.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
