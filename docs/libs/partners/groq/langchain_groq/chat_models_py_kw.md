# Keywords: libs/partners/groq/langchain_groq/chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/groq/langchain_groq/chat_models.py`.

---

### Classs

#### `ChatGroq`

- **Type**: class
- **Description**: Groq Chat large language models API.

To use, you should have the
environment variable `GROQ_API_KEY` set with your API key.

Any parameters that are valid to be passed to the groq.create call
can be 
- **Line**: 69
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:69](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Methods**: `build_extra`, `validate_environment`, `lc_secrets`, `is_lc_serializable`, `_llm_type`, `_get_ls_params`, `_should_stream`, `_generate`, `_stream`, `_default_params`

### Functions

#### `_combine_llm_outputs`

- **Type**: function
- **Description**: Function: _combine_llm_outputs
- **Line**: 763
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:763](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`, `llm_outputs`

#### `_convert_chunk_to_message_chunk`

- **Type**: function
- **Description**: Function: _convert_chunk_to_message_chunk
- **Line**: 1304
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:1304](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `chunk`, `default_class`

#### `_convert_dict_to_message`

- **Type**: function
- **Description**: Convert a dictionary to a LangChain message.

Args:
    _dict: The dictionary.

Returns:
    The LangChain message.
- **Line**: 1371
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:1371](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `_dict`

#### `_convert_message_to_dict`

- **Type**: function
- **Description**: Convert a LangChain message to a dictionary.

Args:
    message: The LangChain message.

Returns:
    The dictionary.
- **Line**: 1217
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:1217](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `message`

#### `_create_chat_result`

- **Type**: function
- **Description**: Function: _create_chat_result
- **Line**: 724
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:724](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`, `response`, `params`

#### `_create_message_dicts`

- **Type**: function
- **Description**: Function: _create_message_dicts
- **Line**: 754
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:754](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`

#### `_create_usage_metadata`

- **Type**: function
- **Description**: Create usage metadata from Groq token usage response.

Args:
    groq_token_usage: Token usage dict from Groq API response.

Returns:
    Usage metadata dict with input/output token details.
- **Line**: 1461
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:1461](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `groq_token_usage`

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling Groq API.
- **Line**: 707
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:707](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 554
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:554](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 514
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:514](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`, `stop`

#### `_is_pydantic_class`

- **Type**: function
- **Description**: Function: _is_pydantic_class
- **Line**: 1210
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:1210](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `obj`

#### `_lc_invalid_tool_call_to_groq_tool_call`

- **Type**: function
- **Description**: Function: _lc_invalid_tool_call_to_groq_tool_call
- **Line**: 1448
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:1448](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `invalid_tool_call`

#### `_lc_tool_call_to_groq_tool_call`

- **Type**: function
- **Description**: Function: _lc_tool_call_to_groq_tool_call
- **Line**: 1437
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:1437](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `tool_call`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of model.
- **Line**: 510
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:510](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`

#### `_should_stream`

- **Type**: function
- **Description**: Determine if a given model call should hit the streaming API.
- **Line**: 531
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:531](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 595
- **Reference**: [libs/partners/groq/langchain_groq/chat_models.py:595](../libs/partners/groq/langchain_groq/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `AnswerWithJustification`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `AsyncClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `AsyncGroq`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `ChatMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Configure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `English`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/langchain_groq/chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
