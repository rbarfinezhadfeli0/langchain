# Keywords: libs/partners/ollama/langchain_ollama/llms.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/ollama/langchain_ollama/llms.py`.

---

### Classs

#### `OllamaLLM`

- **Type**: class
- **Description**: Ollama large language models.

Setup:
    Install `langchain-ollama` and install/run the Ollama server locally:

    ```bash
    pip install -U langchain-ollama
    # Visit https://ollama.com/download
- **Line**: 21
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:21](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Methods**: `_generate_params`, `_llm_type`, `_get_ls_params`, `_set_clients`, `_create_generate_stream`, `_stream_with_aggregation`, `_generate`, `_stream`

### Functions

#### `_create_generate_stream`

- **Type**: function
- **Description**: Function: _create_generate_stream
- **Line**: 352
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:352](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 447
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:447](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `run_manager`

#### `_generate_params`

- **Type**: function
- **Description**: Function: _generate_params
- **Line**: 260
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:260](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 309
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:309](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`, `stop`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of LLM.
- **Line**: 305
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:305](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`

#### `_set_clients`

- **Type**: function
- **Description**: Set clients to use for ollama.
- **Line**: 319
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:319](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 485
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:485](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_stream_with_aggregation`

- **Type**: function
- **Description**: Function: _stream_with_aggregation
- **Line**: 405
- **Reference**: [libs/partners/ollama/langchain_ollama/llms.py:405](../libs/partners/ollama/langchain_ollama/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`, `verbose`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `_utils.merge_auth_headers`

- **Type**: import
- **Description**: Imported module or function: _utils.merge_auth_headers

#### `_utils.parse_url_with_auth`

- **Type**: import
- **Description**: Imported module or function: _utils.parse_url_with_auth

#### `_utils.validate_model`

- **Type**: import
- **Description**: Imported module or function: _utils.validate_model

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

### Identifiers

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `AsyncClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Controls`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Disables`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Download`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Enable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Enables`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `GPUs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Higher`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Increasing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Influences`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `LangSmithParams`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Limits`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Linux`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Mirostat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Nucleus`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Ollama`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Pass`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `PrivateAttr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Random`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Reduces`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Sampling`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py

#### `Sets`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/llms.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
