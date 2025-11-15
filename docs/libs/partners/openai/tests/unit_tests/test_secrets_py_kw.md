# Keywords: libs/partners/openai/tests/unit_tests/test_secrets.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/unit_tests/test_secrets.py`.

---

### Functions

#### `get_api_key`

- **Type**: function
- **Description**: Function: get_api_key
- **Line**: 194
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:194](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: 

#### `test_azure_chat_openai_secrets`

- **Type**: function
- **Description**: Function: test_azure_chat_openai_secrets
- **Line**: 38
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:38](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: 

#### `test_azure_openai_api_key_is_secret_string`

- **Type**: function
- **Description**: Test that the API key is stored as a SecretStr.
- **Line**: 77
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:77](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`

#### `test_azure_openai_api_key_masked_when_passed_from_env`

- **Type**: function
- **Description**: Test that the API key is masked when passed from an environment variable.
- **Line**: 92
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:92](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`, `monkeypatch`, `capsys`

#### `test_azure_openai_api_key_masked_when_passed_via_constructor`

- **Type**: function
- **Description**: Test that the API key is masked when passed via the constructor.
- **Line**: 113
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:113](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`, `capsys`

#### `test_azure_openai_embeddings_secrets`

- **Type**: function
- **Description**: Function: test_azure_openai_embeddings_secrets
- **Line**: 62
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:62](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: 

#### `test_azure_openai_secrets`

- **Type**: function
- **Description**: Function: test_azure_openai_secrets
- **Line**: 50
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:50](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: 

#### `test_azure_openai_uses_actual_secret_value_from_secretstr`

- **Type**: function
- **Description**: Test that the actual secret value is correctly retrieved.
- **Line**: 137
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:137](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`

#### `test_azure_serialized_secrets`

- **Type**: function
- **Description**: Test that the actual secret value is correctly retrieved.
- **Line**: 203
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:203](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`

#### `test_chat_openai_secrets`

- **Type**: function
- **Description**: Function: test_chat_openai_secrets
- **Line**: 20
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:20](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: 

#### `test_openai_api_key_accepts_callable`

- **Type**: function
- **Description**: Test that the API key can be passed as a callable.
- **Line**: 191
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:191](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`

#### `test_openai_api_key_is_secret_string`

- **Type**: function
- **Description**: Test that the API key is stored as a SecretStr.
- **Line**: 152
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:152](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`

#### `test_openai_api_key_masked_when_passed_from_env`

- **Type**: function
- **Description**: Test that the API key is masked when passed from an environment variable.
- **Line**: 159
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:159](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`, `monkeypatch`, `capsys`

#### `test_openai_api_key_masked_when_passed_via_constructor`

- **Type**: function
- **Description**: Test that the API key is masked when passed via the constructor.
- **Line**: 172
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:172](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`, `capsys`

#### `test_openai_embeddings_secrets`

- **Type**: function
- **Description**: Function: test_openai_embeddings_secrets
- **Line**: 32
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:32](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: 

#### `test_openai_secrets`

- **Type**: function
- **Description**: Function: test_openai_secrets
- **Line**: 26
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:26](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: 

#### `test_openai_uses_actual_secret_value_from_secretstr`

- **Type**: function
- **Description**: Test that the actual secret value is correctly retrieved.
- **Line**: 184
- **Reference**: [libs/partners/openai/tests/unit_tests/test_secrets.py:184](../libs/partners/openai/tests/unit_tests/test_secrets_docs.md)
- **Arguments**: `model_class`

### Imports

#### `langchain_core.load.dumpd`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dumpd

#### `langchain_openai.AzureChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.AzureChatOpenAI

#### `langchain_openai.AzureOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.AzureOpenAI

#### `langchain_openai.AzureOpenAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.AzureOpenAIEmbeddings

#### `langchain_openai.ChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.ChatOpenAI

#### `langchain_openai.OpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.OpenAI

#### `langchain_openai.OpenAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.OpenAIEmbeddings

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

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

#### `AzureChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `AzureOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `AzureOpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `CaptureFixture`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `MonkeyPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `S105`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `api_version`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `azure_ad_token`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `azure_endpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `capsys`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `captured`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `dumpd`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `endpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `foo1`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `foo2`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `get_secret_value`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `langchain_openai`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `load`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `mark`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `masked`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `model_class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `monkeypatch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `noqa`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `openai_api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `parametrize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `passed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `print`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py

#### `pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/test_secrets.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
