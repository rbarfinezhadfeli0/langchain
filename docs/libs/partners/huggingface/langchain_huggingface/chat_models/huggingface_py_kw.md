# Keywords: libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py`.

---

### Classs

#### `ChatHuggingFace`

- **Type**: class
- **Description**: Hugging Face LLM's as ChatModels.

Works with `HuggingFaceTextGenInference`, `HuggingFaceEndpoint`,
`HuggingFaceHub`, and `HuggingFacePipeline` LLMs.

Upon instantiating this class, the model_id is re
- **Line**: 308
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:308](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Methods**: `__init__`, `_inherit_llm_properties`, `validate_llm`, `_create_chat_result`, `_generate`, `_should_stream_usage`, `_stream`, `_to_chat_prompt`, `_to_chatml_format`, `_to_chat_result`

#### `TGI_MESSAGE`

- **Type**: class
- **Description**: Message to send to the TextGenInference API.
- **Line**: 77
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:77](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Methods**: 

#### `TGI_RESPONSE`

- **Type**: class
- **Description**: Response from the TextGenInference API.
- **Line**: 69
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:69](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 514
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:514](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`

#### `_convert_chunk_to_message_chunk`

- **Type**: function
- **Description**: Function: _convert_chunk_to_message_chunk
- **Line**: 232
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:232](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `chunk`, `default_class`

#### `_convert_dict_to_message`

- **Type**: function
- **Description**: Convert a dictionary to a LangChain message.

Args:
    _dict: The dictionary.

Returns:
    The LangChain message.
- **Line**: 167
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:167](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `_dict`

#### `_convert_message_to_dict`

- **Type**: function
- **Description**: Convert a LangChain message to a dictionary.

Args:
    message: The LangChain message.

Returns:
    The dictionary.
- **Line**: 109
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:109](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `message`

#### `_create_chat_result`

- **Type**: function
- **Description**: Function: _create_chat_result
- **Line**: 583
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:583](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`, `response`

#### `_create_message_dicts`

- **Type**: function
- **Description**: Function: _create_message_dicts
- **Line**: 1108
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:1108](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`, `messages`, `stop`

#### `_default_params`

- **Type**: function
- **Description**: Get default parameters for calling Hugging Face Inference Providers API.
- **Line**: 1118
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:1118](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 609
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:609](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`, `stream`

#### `_inherit_llm_properties`

- **Type**: function
- **Description**: Inherit properties from the wrapped LLM instance if not explicitly set.
- **Line**: 522
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:522](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`

#### `_is_huggingface_endpoint`

- **Type**: function
- **Description**: Function: _is_huggingface_endpoint
- **Line**: 300
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:300](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `llm`

#### `_is_huggingface_hub`

- **Type**: function
- **Description**: Function: _is_huggingface_hub
- **Line**: 220
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:220](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `llm`

#### `_is_huggingface_pipeline`

- **Type**: function
- **Description**: Function: _is_huggingface_pipeline
- **Line**: 304
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:304](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `llm`

#### `_is_huggingface_textgen_inference`

- **Type**: function
- **Description**: Function: _is_huggingface_textgen_inference
- **Line**: 288
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:288](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `llm`

#### `_lc_invalid_tool_call_to_hf_tool_call`

- **Type**: function
- **Description**: Function: _lc_invalid_tool_call_to_hf_tool_call
- **Line**: 96
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:96](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `invalid_tool_call`

#### `_lc_tool_call_to_hf_tool_call`

- **Type**: function
- **Description**: Function: _lc_tool_call_to_hf_tool_call
- **Line**: 85
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:85](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `tool_call`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 1133
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:1133](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`

#### `_resolve_model_id`

- **Type**: function
- **Description**: Resolve the model_id from the LLM's inference_server_url.
- **Line**: 880
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:880](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`

#### `_should_stream_usage`

- **Type**: function
- **Description**: Determine whether to include usage metadata in streaming output.

For backwards compatibility, we check for `stream_options` passed
explicitly to kwargs or in the model_kwargs and override self.stream
- **Line**: 689
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:689](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 708
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:708](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_to_chat_prompt`

- **Type**: function
- **Description**: Convert a list of messages into a prompt format expected by wrapped LLM.
- **Line**: 833
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:833](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`, `messages`

#### `_to_chat_result`

- **Type**: function
- **Description**: Function: _to_chat_result
- **Line**: 867
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:867](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `llm_result`

#### `_to_chatml_format`

- **Type**: function
- **Description**: Convert LangChain message to ChatML format.
- **Line**: 852
- **Reference**: [libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py:852](../libs/partners/huggingface/langchain_huggingface/chat_models/huggingface_docs.md)
- **Arguments**: `self`, `message`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Angeles`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `AutoTokenizer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatCompletionOutputUsage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatML`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatModels`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Different`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `English`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Face`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Francisco`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `French`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `FunctionMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `GetPopulation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `GetWeather`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/chat_models/huggingface.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
