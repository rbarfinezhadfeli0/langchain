# Keywords: libs/partners/mistralai/langchain_mistralai/chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/mistralai/langchain_mistralai/chat_models.py`.

---

### Classs

#### `ChatMistralAI`

- **Type**: class
- **Description**: A chat model that uses the Mistral AI API.
- **Line**: 446
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:446](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Methods**: `build_extra`, `_default_params`, `_get_ls_params`, `_client_params`, `completion_with_retry`, `_combine_llm_outputs`, `validate_environment`, `_generate`, `_create_chat_result`, `_create_message_dicts`

### Functions

#### `_base62_encode`

- **Type**: function
- **Description**: Encode a number in base62 and ensures result is of a specified length.
- **Line**: 105
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:105](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `num`

#### `_clean_block`

- **Type**: function
- **Description**: Function: _clean_block
- **Line**: 343
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:343](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `block`

#### `_client_params`

- **Type**: function
- **Description**: Get the parameters used for the client.
- **Line**: 537
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:537](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`

#### `_combine_llm_outputs`

- **Type**: function
- **Description**: Function: _combine_llm_outputs
- **Line**: 571
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:571](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`, `llm_outputs`

#### `_completion_with_retry`

- **Type**: function
- **Description**: Function: _completion_with_retry
- **Line**: 548
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:548](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: 

#### `_convert_chunk_to_message_chunk`

- **Type**: function
- **Description**: Function: _convert_chunk_to_message_chunk
- **Line**: 231
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:231](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `chunk`, `default_class`, `index`, `index_type`, `output_version`

#### `_convert_message_to_mistral_chat_message`

- **Type**: function
- **Description**: Function: _convert_message_to_mistral_chat_message
- **Line**: 358
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:358](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `message`

#### `_convert_mistral_chat_message_to_message`

- **Type**: function
- **Description**: Function: _convert_mistral_chat_message_to_message
- **Line**: 131
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:131](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `_message`

#### `_convert_to_openai_response_format`

- **Type**: function
- **Description**: Perform same op as in ChatOpenAI, but do not pass through Pydantic BaseModels.
- **Line**: 1167
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:1167](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `schema`

#### `_convert_tool_call_id_to_mistral_compatible`

- **Type**: function
- **Description**: Convert a tool call ID to a Mistral-compatible format.
- **Line**: 119
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:119](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `tool_call_id`

#### `_create_chat_result`

- **Type**: function
- **Description**: Function: _create_chat_result
- **Line**: 650
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:650](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`, `response`

#### `_create_message_dicts`

- **Type**: function
- **Description**: Function: _create_message_dicts
- **Line**: 675
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:675](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`

#### `_create_retry_decorator`

- **Type**: function
- **Description**: Return a tenacity retry decorator, preconfigured to handle exceptions.
- **Line**: 89
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:89](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `llm`, `run_manager`

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling the API.
- **Line**: 506
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:506](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`

#### `_format_invalid_tool_call_for_mistral`

- **Type**: function
- **Description**: Format LangChain InvalidToolCall to dict expected by Mistral.
- **Line**: 329
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:329](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `invalid_tool_call`

#### `_format_tool_call_for_mistral`

- **Type**: function
- **Description**: Format LangChain ToolCall to dict expected by Mistral.
- **Line**: 315
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:315](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `tool_call`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 635
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:635](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`, `stream`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 519
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:519](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`, `stop`

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 1139
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:1139](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`

#### `_is_valid_mistral_tool_call_id`

- **Type**: function
- **Description**: Check if tool call ID is nine character string consisting of a-z, A-Z, 0-9.
- **Line**: 100
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:100](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `tool_call_id`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of chat model.
- **Line**: 1144
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:1144](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`

#### `_raise_on_error`

- **Type**: function
- **Description**: Raise an error if the response is an error.
- **Line**: 164
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:164](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `response`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 688
- **Reference**: [libs/partners/mistralai/langchain_mistralai/chat_models.py:688](../libs/partners/mistralai/langchain_mistralai/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `AbstractAsyncContextManager`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Accept`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `AnswerWithJustification`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `AsyncClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Authorization`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `BaseModels`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Bearer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `ChatMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `DONE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Decode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Encode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `EventSource`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
