# Keywords: libs/partners/anthropic/langchain_anthropic/llms.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/langchain_anthropic/llms.py`.

---

### Classs

#### `AnthropicLLM`

- **Type**: class
- **Description**: Anthropic text completion large language model (legacy LLM).

To use, you should have the environment variable `ANTHROPIC_API_KEY`
set with your API key, or pass it as a named parameter to the constru
- **Line**: 134
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:134](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Methods**: `raise_warning`, `_llm_type`, `lc_secrets`, `is_lc_serializable`, `_identifying_params`, `_get_ls_params`, `_format_messages`, `_call`, `convert_prompt`, `_stream`

#### `_AnthropicCommon`

- **Type**: class
- **Description**: Class definition: _AnthropicCommon
- **Line**: 25
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:25](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Methods**: `build_extra`, `validate_environment`, `_default_params`, `_identifying_params`, `_get_anthropic_stop`

### Functions

#### `_call`

- **Type**: function
- **Description**: Call out to Anthropic's completion endpoint.

Args:
    prompt: The prompt to pass into the model.
    stop: Optional list of stop words to use when generating.
    run_manager: Optional callback mana
- **Line**: 249
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:249](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling Anthropic API.
- **Line**: 109
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:109](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`

#### `_format_messages`

- **Type**: function
- **Description**: Convert prompt to Messages API format.
- **Line**: 210
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:210](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`, `prompt`

#### `_get_anthropic_stop`

- **Type**: function
- **Description**: Function: _get_anthropic_stop
- **Line**: 128
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:128](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`, `stop`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 195
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:195](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`, `stop`

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 181
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:181](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 166
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:166](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Call Anthropic completion_stream and return the resulting generator.

Args:
    prompt: The prompt to pass into the model.
    stop: Optional list of stop words to use when generating.
    run_manager
- **Line**: 334
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:334](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `build_extra`

- **Type**: function
- **Description**: Function: build_extra
- **Line**: 84
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:84](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `cls`, `values`

#### `convert_prompt`

- **Type**: function
- **Description**: Convert a `PromptValue` to a string.
- **Line**: 298
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:298](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`, `prompt`

#### `get_num_tokens`

- **Type**: function
- **Description**: Calculate number of tokens.
- **Line**: 424
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:424](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`, `text`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Whether this class can be serialized by langchain.
- **Line**: 176
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:176](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `cls`

#### `lc_secrets`

- **Type**: function
- **Description**: Return a mapping of secret keys to environment variables.
- **Line**: 171
- **Reference**: [libs/partners/anthropic/langchain_anthropic/llms.py:171](../libs/partners/anthropic/langchain_anthropic/llms_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `anthropic`

- **Type**: import
- **Description**: Imported module or function: anthropic

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_core.callbacks.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.language_models.LangSmithParams`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LangSmithParams

#### `langchain_core.language_models.llms.LLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.LLM

#### `langchain_core.outputs.GenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.GenerationChunk

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.utils.get_pydantic_field_names`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.get_pydantic_field_names

#### `langchain_core.utils.utils._build_model_kwargs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.utils._build_model_kwargs

#### `langchain_core.utils.utils.from_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.utils.from_env

#### `langchain_core.utils.utils.secret_from_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.utils.secret_from_env

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `AsyncAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Clean`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Completion`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Denotes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Just`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Keep`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `LangSmithParams`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Messages`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/llms.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
