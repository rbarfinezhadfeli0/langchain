# Keywords: libs/partners/fireworks/tests/unit_tests/test_llms.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/fireworks/tests/unit_tests/test_llms.py`.

---

### Functions

#### `test_fireworks_api_key_is_secret_string`

- **Type**: function
- **Description**: Test that the API key is stored as a SecretStr.
- **Line**: 11
- **Reference**: [libs/partners/fireworks/tests/unit_tests/test_llms.py:11](../libs/partners/fireworks/tests/unit_tests/test_llms_docs.md)
- **Arguments**: 

#### `test_fireworks_api_key_masked_when_passed_from_env`

- **Type**: function
- **Description**: Test that the API key is masked when passed from an environment variable.
- **Line**: 31
- **Reference**: [libs/partners/fireworks/tests/unit_tests/test_llms.py:31](../libs/partners/fireworks/tests/unit_tests/test_llms_docs.md)
- **Arguments**: `monkeypatch`, `capsys`

#### `test_fireworks_api_key_masked_when_passed_via_constructor`

- **Type**: function
- **Description**: Test that the API key is masked when passed via the constructor.
- **Line**: 47
- **Reference**: [libs/partners/fireworks/tests/unit_tests/test_llms.py:47](../libs/partners/fireworks/tests/unit_tests/test_llms_docs.md)
- **Arguments**: `capsys`

#### `test_fireworks_model_params`

- **Type**: function
- **Description**: Function: test_fireworks_model_params
- **Line**: 74
- **Reference**: [libs/partners/fireworks/tests/unit_tests/test_llms.py:74](../libs/partners/fireworks/tests/unit_tests/test_llms_docs.md)
- **Arguments**: 

#### `test_fireworks_uses_actual_secret_value_from_secretstr`

- **Type**: function
- **Description**: Test that the actual secret value is correctly retrieved.
- **Line**: 63
- **Reference**: [libs/partners/fireworks/tests/unit_tests/test_llms.py:63](../libs/partners/fireworks/tests/unit_tests/test_llms_docs.md)
- **Arguments**: 

### Imports

#### `langchain_fireworks.Fireworks`

- **Type**: import
- **Description**: Imported module or function: langchain_fireworks.Fireworks

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

#### `pytest.CaptureFixture`

- **Type**: import
- **Description**: Imported module or function: pytest.CaptureFixture

#### `pytest.MonkeyPatch`

- **Type**: import
- **Description**: Imported module or function: pytest.MonkeyPatch

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `CaptureFixture`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `Fireworks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `MonkeyPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `_get_ls_params`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `accounts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `alias`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `capsys`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `captured`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `fireworks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `fireworks_api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `get_secret_value`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `instruct`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `langchain_fireworks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `ls_max_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `ls_model_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `ls_model_type`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `ls_params`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `ls_provider`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `ls_temperature`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `masked`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `max_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `mixtral`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `monkeypatch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `noqa`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `params`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `passed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `print`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `pytest`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `readouterr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `retrieved`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py

#### `secret`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/tests/unit_tests/test_llms.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
