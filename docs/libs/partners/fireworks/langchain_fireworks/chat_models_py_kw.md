# Keywords: libs/partners/fireworks/langchain_fireworks/chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/fireworks/langchain_fireworks/chat_models.py`.

---

### Classs

#### `ChatFireworks`

- **Type**: class
- **Description**: `Fireworks` Chat large language models API.

To use, you should have the
environment variable `FIREWORKS_API_KEY` set with your API key.

Any parameters that are valid to be passed to the fireworks.cr
- **Line**: 264
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:264](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Methods**: `lc_secrets`, `get_lc_namespace`, `lc_attributes`, `is_lc_serializable`, `build_extra`, `validate_environment`, `_default_params`, `_get_ls_params`, `_combine_llm_outputs`, `_stream`

### Functions

#### `_combine_llm_outputs`

- **Type**: function
- **Description**: Function: _combine_llm_outputs
- **Line**: 440
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:440](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `llm_outputs`

#### `_convert_chunk_to_message_chunk`

- **Type**: function
- **Description**: Function: _convert_chunk_to_message_chunk
- **Line**: 202
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:202](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `chunk`, `default_class`

#### `_convert_dict_to_message`

- **Type**: function
- **Description**: Convert a dictionary to a LangChain message.

Args:
    _dict: The dictionary.

Returns:
    The LangChain message.
- **Line**: 86
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:86](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `_dict`

#### `_convert_message_to_dict`

- **Type**: function
- **Description**: Convert a LangChain message to a dictionary.

Args:
    message: The LangChain message.

Returns:
    The dictionary.
- **Line**: 141
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:141](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `message`

#### `_create_chat_result`

- **Type**: function
- **Description**: Function: _create_chat_result
- **Line**: 528
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:528](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `response`

#### `_create_message_dicts`

- **Type**: function
- **Description**: Function: _create_message_dicts
- **Line**: 519
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:519](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling Fireworks API.
- **Line**: 408
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:408](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 496
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:496](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`, `stream`

#### `_get_invocation_params`

- **Type**: function
- **Description**: Get the parameters used to invoke the model.
- **Line**: 623
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:623](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `stop`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 423
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:423](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `stop`

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 619
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:619](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`

#### `_is_pydantic_class`

- **Type**: function
- **Description**: Function: _is_pydantic_class
- **Line**: 1033
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:1033](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `obj`

#### `_lc_invalid_tool_call_to_fireworks_tool_call`

- **Type**: function
- **Description**: Function: _lc_invalid_tool_call_to_fireworks_tool_call
- **Line**: 1048
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:1048](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `invalid_tool_call`

#### `_lc_tool_call_to_fireworks_tool_call`

- **Type**: function
- **Description**: Function: _lc_tool_call_to_fireworks_tool_call
- **Line**: 1037
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:1037](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `tool_call`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of chat model.
- **Line**: 635
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:635](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 461
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:461](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `bind_tools`

- **Type**: function
- **Description**: Bind tool-like objects to this chat model.

Assumes model is compatible with Fireworks tool-calling API.

Args:
    tools: A list of tool definitions to bind to this chat model.
        Supports any t
- **Line**: 639
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:639](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `self`, `tools`

#### `build_extra`

- **Type**: function
- **Description**: Build extra kwargs from additional params that were passed in.
- **Line**: 373
- **Reference**: [libs/partners/fireworks/langchain_fireworks/chat_models.py:373](../libs/partners/fireworks/langchain_fireworks/chat_models_docs.md)
- **Arguments**: `cls`, `values`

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

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `AnswerWithJustification`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `AsyncFireworks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `ChatMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Environment`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Fireworks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `FunctionMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Happens`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `Holds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py

#### `HumanMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/fireworks/langchain_fireworks/chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
