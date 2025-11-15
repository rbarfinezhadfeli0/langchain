# Keywords: libs/partners/openai/langchain_openai/llms/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/langchain_openai/llms/base.py`.

---

### Classs

#### `BaseOpenAI`

- **Type**: class
- **Description**: Base OpenAI large language model class.

Setup:
    Install `langchain-openai` and set environment variable `OPENAI_API_KEY`.

    ```bash
    pip install -U langchain-openai
    export OPENAI_API_KEY
- **Line**: 53
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:53](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Methods**: `build_extra`, `validate_environment`, `_default_params`, `_stream`, `_generate`, `get_sub_prompts`, `create_llm_result`, `_invocation_params`, `_identifying_params`, `_llm_type`

#### `OpenAI`

- **Type**: class
- **Description**: OpenAI completion model integration.

Setup:
    Install `langchain-openai` and set environment variable `OPENAI_API_KEY`.

    ```bash
    pip install -U langchain-openai
    export OPENAI_API_KEY="y
- **Line**: 733
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:733](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Methods**: `get_lc_namespace`, `is_lc_serializable`, `_invocation_params`, `lc_secrets`, `lc_attributes`

### Functions

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling OpenAI API.
- **Line**: 338
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:338](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `self`

#### `_generate`

- **Type**: function
- **Description**: Call out to OpenAI's endpoint with k unique prompts.

Args:
    prompts: The prompts to pass into the model.
    stop: Optional list of stop words to use when generating.
    run_manager: Optional cal
- **Line**: 422
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:422](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `run_manager`

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 621
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:621](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `self`

#### `_invocation_params`

- **Type**: function
- **Description**: Function: _invocation_params
- **Line**: 844
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:844](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 626
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:626](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 366
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:366](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_stream_response_to_generation_chunk`

- **Type**: function
- **Description**: Convert a stream response to a generation chunk.
- **Line**: 38
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:38](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `stream_response`

#### `_update_token_usage`

- **Type**: function
- **Description**: Update token usage.
- **Line**: 26
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:26](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `keys`, `response`, `token_usage`

#### `build_extra`

- **Type**: function
- **Description**: Build extra kwargs from additional params that were passed in.
- **Line**: 290
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:290](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `cls`, `values`

#### `create_llm_result`

- **Type**: function
- **Description**: Create the LLMResult from the choices and prompts.
- **Line**: 584
- **Reference**: [libs/partners/openai/langchain_openai/llms/base.py:584](../libs/partners/openai/langchain_openai/llms/base_docs.md)
- **Arguments**: `self`, `choices`, `prompts`, `params`, `token_usage`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Collection`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Collection

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

### Identifiers

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Adjust`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `AsyncClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `AsyncOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Azure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Batch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Because`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Collection`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Configure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Generates`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Holds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `However`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Include`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Includes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Known`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/llms/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
