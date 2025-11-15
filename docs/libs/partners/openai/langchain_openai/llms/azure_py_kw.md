# Keywords: libs/partners/openai/langchain_openai/llms/azure.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/langchain_openai/llms/azure.py`.

---

### Classs

#### `AzureOpenAI`

- **Type**: class
- **Description**: Azure-specific OpenAI large language models.

To use, you should have the `openai` python package installed, and the
environment variable `OPENAI_API_KEY` set with your API key.

Any parameters that a
- **Line**: 20
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:20](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Methods**: `get_lc_namespace`, `lc_secrets`, `is_lc_serializable`, `validate_environment`, `_identifying_params`, `_invocation_params`, `_get_ls_params`, `_llm_type`, `lc_attributes`

### Functions

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 210
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:210](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `self`, `stop`

#### `_identifying_params`

- **Type**: function
- **Description**: Function: _identifying_params
- **Line**: 199
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:199](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `self`

#### `_invocation_params`

- **Type**: function
- **Description**: Function: _invocation_params
- **Line**: 206
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:206](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 222
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:222](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "llms", "openai"]`
- **Line**: 99
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:99](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `cls`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return whether this model can be serialized by LangChain.
- **Line**: 116
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:116](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `cls`

#### `lc_attributes`

- **Type**: function
- **Description**: Attributes relevant to tracing.
- **Line**: 227
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:227](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `self`

#### `lc_secrets`

- **Type**: function
- **Description**: Mapping of secret keys to environment variables.
- **Line**: 108
- **Reference**: [libs/partners/openai/langchain_openai/llms/azure.py:108](../libs/partners/openai/langchain_openai/llms/azure_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_core.language_models.LangSmithParams`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LangSmithParams

#### `langchain_core.utils.from_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.from_env

#### `langchain_core.utils.secret_from_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.secret_from_env

#### `langchain_openai.llms.base.BaseOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.llms.base.BaseOpenAI

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `openai`

- **Type**: import
- **Description**: Imported module or function: openai

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `Active`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `AsyncAzureOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Azure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `BaseOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Directory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `LangSmithParams`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Legacy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `Your`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `accordingly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `alias`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `api_version`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `async_client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `async_specific`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py

#### `azure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/azure.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
