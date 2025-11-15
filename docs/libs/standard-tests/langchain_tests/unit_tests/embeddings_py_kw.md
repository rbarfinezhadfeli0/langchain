# Keywords: libs/standard-tests/langchain_tests/unit_tests/embeddings.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/langchain_tests/unit_tests/embeddings.py`.

---

### Classs

#### `EmbeddingsTests`

- **Type**: class
- **Description**: Embeddings tests base class.
- **Line**: 14
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:14](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Methods**: `embeddings_class`, `embedding_model_params`, `model`

#### `EmbeddingsUnitTests`

- **Type**: class
- **Description**: Base class for embeddings unit tests.

Test subclasses must implement the `embeddings_class` property to specify the
embeddings model to be tested. You can also override the
`embedding_model_params` p
- **Line**: 33
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:33](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Methods**: `test_init`, `init_from_env_params`, `test_init_from_env`

### Functions

#### `embedding_model_params`

- **Type**: function
- **Description**: Embeddings model parameters.
- **Line**: 23
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:23](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Arguments**: `self`

#### `embeddings_class`

- **Type**: function
- **Description**: Embeddings class.
- **Line**: 19
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:19](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Arguments**: `self`

#### `init_from_env_params`

- **Type**: function
- **Description**: Init from env params.

This property is used in unit tests to test initialization from environment
variables. It should return a tuple of three dictionaries that specify the
environment variables, add
- **Line**: 103
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:103](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Arguments**: `self`

#### `model`

- **Type**: function
- **Description**: Embeddings model fixture.
- **Line**: 28
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:28](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Arguments**: `self`

#### `test_init`

- **Type**: function
- **Description**: Test model initialization.

??? note "Troubleshooting"

    If this test fails, ensure that `embedding_model_params` is specified
    and the model can be initialized from those params.
- **Line**: 91
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:91](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Arguments**: `self`

#### `test_init_from_env`

- **Type**: function
- **Description**: Test initialization from environment variables.

Relies on the `init_from_env_params` property.
Test is skipped if that property is not set.

??? note "Troubleshooting"

    If this test fails, ensure
- **Line**: 113
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/embeddings.py:113](../libs/standard-tests/langchain_tests/unit_tests/embeddings_docs.md)
- **Arguments**: `self`

### Imports

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_tests.base.BaseStandardTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.base.BaseStandardTests

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `unittest.mock`

- **Type**: import
- **Description**: Imported module or function: unittest.mock

### Identifiers

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `BaseStandardTests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Init`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `MyEmbeddingsModel`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Overriding`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Relies`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `TestMyEmbeddingsModelUnit`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Testing`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Troubleshooting`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Tuple`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `details`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `dictionaries`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `dicts`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `during`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `embeddings_params`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `enable`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `env_params`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `environ`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `expected_attrs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `fails`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `fixture`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py

#### `get_secret_value`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/embeddings.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
