# Keywords: libs/partners/perplexity/langchain_perplexity/chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/perplexity/langchain_perplexity/chat_models.py`.

---

### Classs

#### `ChatPerplexity`

- **Type**: class
- **Description**: `Perplexity AI` Chat models API.

Setup:
    To use, you should have the environment variable `PPLX_API_KEY` set to your API key.
    Any parameters that are valid to be passed to the openai.create ca
- **Line**: 85
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:85](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Methods**: `lc_secrets`, `build_extra`, `validate_environment`, `_default_params`, `_convert_message_to_dict`, `_create_message_dicts`, `_convert_delta_to_message_chunk`, `_stream`, `_generate`, `_invocation_params`

### Functions

#### `_convert_delta_to_message_chunk`

- **Type**: function
- **Description**: Function: _convert_delta_to_message_chunk
- **Line**: 286
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:286](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`, `_dict`, `default_class`

#### `_convert_message_to_dict`

- **Type**: function
- **Description**: Function: _convert_message_to_dict
- **Line**: 262
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:262](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`, `message`

#### `_create_message_dicts`

- **Type**: function
- **Description**: Function: _create_message_dicts
- **Line**: 275
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:275](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`

#### `_create_usage_metadata`

- **Type**: function
- **Description**: Create UsageMetadata from Perplexity token usage data.

Args:
    token_usage: Dictionary containing token usage information from Perplexity API.

Returns:
    UsageMetadata with properly structured t
- **Line**: 59
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:59](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `token_usage`

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling PerplexityChat API.
- **Line**: 253
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:253](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 394
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:394](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_invocation_params`

- **Type**: function
- **Description**: Get the parameters used to invoke the model.
- **Line**: 438
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:438](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`

#### `_is_pydantic_class`

- **Type**: function
- **Description**: Function: _is_pydantic_class
- **Line**: 55
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:55](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `obj`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of chat model.
- **Line**: 444
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:444](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 315
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:315](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `build_extra`

- **Type**: function
- **Description**: Build extra kwargs from additional params that were passed in.
- **Line**: 209
- **Reference**: [libs/partners/perplexity/langchain_perplexity/chat_models.py:209](../libs/partners/perplexity/langchain_perplexity/chat_models_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `ChatCompletion`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `ChatMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `FunctionMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Holds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `HumanMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
