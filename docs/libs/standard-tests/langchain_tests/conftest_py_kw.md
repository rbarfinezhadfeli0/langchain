# Keywords: libs/standard-tests/langchain_tests/conftest.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/langchain_tests/conftest.py`.

---

### Classs

#### `CustomPersister`

- **Type**: class
- **Description**: A custom persister for VCR that uses the `CustomSerializer`.
- **Line**: 54
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:54](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Methods**: `load_cassette`, `save_cassette`

#### `CustomSerializer`

- **Type**: class
- **Description**: Custom serializer for VCR cassettes using YAML and gzip.

We're using a custom serializer to avoid the default yaml serializer
used by VCR, which is not designed to be safe for untrusted input.

This 
- **Line**: 19
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:19](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Methods**: `serialize`, `deserialize`

### Functions

#### `_base_vcr_config`

- **Type**: function
- **Description**: Return VCR configuration that every cassette will receive.

(Anything permitted by `vcr.VCR(**kwargs)` can be put here.)
- **Line**: 102
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:102](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Arguments**: 

#### `deserialize`

- **Type**: function
- **Description**: Decompress data and convert it from YAML.
- **Line**: 46
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:46](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Arguments**: `data`

#### `load_cassette`

- **Type**: function
- **Description**: Load a cassette from a file.
- **Line**: 58
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:58](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Arguments**: `cls`, `cassette_path`, `serializer`

#### `save_cassette`

- **Type**: function
- **Description**: Save a cassette to a file.
- **Line**: 75
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:75](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Arguments**: `cassette_path`, `cassette_dict`, `serializer`

#### `serialize`

- **Type**: function
- **Description**: Convert cassette to YAML and compress it.
- **Line**: 31
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:31](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Arguments**: `cassette_dict`

#### `vcr_config`

- **Type**: function
- **Description**: VCR config fixture.
- **Line**: 119
- **Reference**: [libs/standard-tests/langchain_tests/conftest.py:119](../libs/standard-tests/langchain_tests/conftest_docs.md)
- **Arguments**: `_base_vcr_config`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `gzip`

- **Type**: import
- **Description**: Imported module or function: gzip

#### `os.PathLike`

- **Type**: import
- **Description**: Imported module or function: os.PathLike

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `vcr.VCR`

- **Type**: import
- **Description**: Imported module or function: vcr.VCR

#### `vcr.persisters.filesystem.CassetteNotFoundError`

- **Type**: import
- **Description**: Imported module or function: vcr.persisters.filesystem.CassetteNotFoundError

#### `vcr.request.Request`

- **Type**: import
- **Description**: Imported module or function: vcr.request.Request

#### `yaml`

- **Type**: import
- **Description**: Imported module or function: yaml

### Identifiers

#### `Anything`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Cassette`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `CassetteNotFoundError`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Decompress`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `PLACEHOLDER`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `PathLike`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Pytest`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Request`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `YAML`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `allow_playback_repeats`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `associated`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `authorization`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `body`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `bytes`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `cassette`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `cassette_dict`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `cassette_folder`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `cassette_library_dir`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `cassette_path`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `cassettes`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `compress`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `compressed`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `conftest`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `convert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `copy`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `debugging`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py

#### `decode`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/conftest.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
