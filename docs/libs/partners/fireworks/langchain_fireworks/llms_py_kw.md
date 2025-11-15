# Keywords: libs/partners/fireworks/langchain_fireworks/llms.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/fireworks/langchain_fireworks/llms.py`.

---

### Classs

#### `Fireworks`

- **Type**: class
- **Description**: LLM models from `Fireworks`.

To use, you'll need an [API key](https://fireworks.ai). This can be passed in as
init param `fireworks_api_key` or set as environment variable
`FIREWORKS_API_KEY`.

[Fire
- **Line**: 24
- **Reference**: [libs/partners/fireworks/langchain_fireworks/llms.py:24](../libs/partners/fireworks/langchain_fireworks/llms_docs.md)
- **Methods**: `build_extra`, `_llm_type`, `_format_output`, `get_user_agent`, `default_params`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Call out to Fireworks's text generation endpoint.

Args:
    prompt: The prompt to pass into the model.
    stop: Optional list of stop sequences to use.
    run_manager: (Not used) Optional callback 
- **Line**: 124
- **Reference**: [libs/partners/fireworks/langchain_fireworks/llms.py:124](../libs/partners/fireworks/langchain_fireworks/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_format_output`

- **Type**: function
- **Description**: Function: _format_output
- **Line**: 106
- **Reference**: [libs/partners/fireworks/langchain_fireworks/llms.py:106](../libs/partners/fireworks/langchain_fireworks/llms_docs.md)
- **Arguments**: `self`, `output`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of model.
- **Line**: 102
- **Reference**: [libs/partners/fireworks/langchain_fireworks/llms.py:102](../libs/partners/fireworks/langchain_fireworks/llms_docs.md)
- **Arguments**: `self`

#### `build_extra`

- **Type**: function
- **Description**: Build extra kwargs from additional params that were passed in.
- **Line**: 96
- **Reference**: [libs/partners/fireworks/langchain_fireworks/llms.py:96](../libs/partners/fireworks/langchain_fireworks/llms_docs.md)
- **Arguments**: `cls`, `values`

#### `default_params`

- **Type**: function
- **Description**: Function: default_params
- **Line**: 114
- **Reference**: [libs/partners/fireworks/langchain_fireworks/llms.py:114](../libs/partners/fireworks/langchain_fireworks/llms_docs.md)
- **Arguments**: `self`

#### `get_user_agent`

- **Type**: function
- **Description**: Function: get_user_agent
- **Line**: 110
- **Reference**: [libs/partners/fireworks/langchain_fireworks/llms.py:110](../libs/partners/fireworks/langchain_fireworks/llms_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `aiohttp.ClientSession`

- **Type**: import
- **Description**: Imported module or function: aiohttp.ClientSession

#### `aiohttp.ClientTimeout`

- **Type**: import
- **Description**: Imported module or function: aiohttp.ClientTimeout

#### `langchain_core.callbacks.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.language_models.llms.LLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.LLM

#### `langchain_core.utils.get_pydantic_field_names`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.get_pydantic_field_names

#### `langchain_core.utils.utils._build_model_kwargs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.utils._build_model_kwargs

#### `langchain_core.utils.utils.secret_from_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.utils.secret_from_env

#### `langchain_fireworks.version.__version__`

- **Type**: import
- **Description**: Imported module or function: langchain_fireworks.version.__version__

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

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

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Authorization`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Bearer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `ClientSession`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `ClientTimeout`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Completion`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Higher`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Holds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Server`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Tell`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Timeout`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Used`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `Wrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `__version__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `_build_model_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `adjust`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `aiohttp`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `alias`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `all_required_field_names`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/llms.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
