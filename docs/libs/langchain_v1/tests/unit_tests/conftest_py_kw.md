# Keywords: libs/langchain_v1/tests/unit_tests/conftest.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/conftest.py`.

---

### Functions

#### `pytest_addoption`

- **Type**: function
- **Description**: Add custom command line options to pytest.
- **Line**: 53
- **Reference**: [libs/langchain_v1/tests/unit_tests/conftest.py:53](../libs/langchain_v1/tests/unit_tests/conftest_docs.md)
- **Arguments**: `parser`

#### `pytest_collection_modifyitems`

- **Type**: function
- **Description**: Add implementations for handling custom markers.

At the moment, this adds support for a custom `requires` marker.

The `requires` marker is used to denote tests that require one or more packages
to b
- **Line**: 67
- **Reference**: [libs/langchain_v1/tests/unit_tests/conftest.py:67](../libs/langchain_v1/tests/unit_tests/conftest_docs.md)
- **Arguments**: `config`, `items`

#### `pytest_recording_configure`

- **Type**: function
- **Description**: Function: pytest_recording_configure
- **Line**: 48
- **Reference**: [libs/langchain_v1/tests/unit_tests/conftest.py:48](../libs/langchain_v1/tests/unit_tests/conftest_docs.md)
- **Arguments**: `config`, `vcr`

#### `remove_request_headers`

- **Type**: function
- **Description**: Remove sensitive headers from the request.
- **Line**: 21
- **Reference**: [libs/langchain_v1/tests/unit_tests/conftest.py:21](../libs/langchain_v1/tests/unit_tests/conftest_docs.md)
- **Arguments**: `request`

#### `remove_response_headers`

- **Type**: function
- **Description**: Remove sensitive headers from the response.
- **Line**: 29
- **Reference**: [libs/langchain_v1/tests/unit_tests/conftest.py:29](../libs/langchain_v1/tests/unit_tests/conftest_docs.md)
- **Arguments**: `response`

#### `vcr_config`

- **Type**: function
- **Description**: Extend the default configuration coming from langchain_tests.
- **Line**: 37
- **Reference**: [libs/langchain_v1/tests/unit_tests/conftest.py:37](../libs/langchain_v1/tests/unit_tests/conftest_docs.md)
- **Arguments**: `_base_vcr_config`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `importlib.util`

- **Type**: import
- **Description**: Imported module or function: importlib.util

#### `langchain_tests.conftest.CustomPersister`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.conftest.CustomPersister

#### `langchain_tests.conftest.CustomSerializer`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.conftest.CustomSerializer

#### `langchain_tests.conftest._base_vcr_config`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.conftest._base_vcr_config

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `vcr.VCR`

- **Type**: import
- **Description**: Imported module or function: vcr.VCR

### Identifiers

#### `ARG001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `CustomPersister`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `CustomSerializer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Extend`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `F811`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Never`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `PLACEHOLDER`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Package`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `REDACTED`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Requires`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Skipping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `Used`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `_base_vcr_config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `add_marker`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `addoption`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `adds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `before_record_request`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `before_record_response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `checked`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `coming`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py

#### `command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/conftest.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
