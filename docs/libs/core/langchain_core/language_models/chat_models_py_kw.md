# Keywords: libs/core/langchain_core/language_models/chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/language_models/chat_models.py`.

---

### Classs

#### `BaseChatModel`

- **Type**: class
- **Description**: Base class for chat models.

Key imperative methods:
    Methods that actually call the underlying model.

    This table provides a brief overview of the main imperative methods. Please see the base 
- **Line**: 248
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:248](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Methods**: `_serialized`, `OutputType`, `_convert_input`, `invoke`, `_should_stream`, `stream`, `_combine_llm_outputs`, `_convert_cached_generations`, `_get_invocation_params`, `_get_ls_params`

#### `SimpleChatModel`

- **Type**: class
- **Description**: Simplified implementation for a chat model to inherit from.

!!! note
    This implementation is primarily here for backwards compatibility. For new
    implementations, please use `BaseChatModel` dir
- **Line**: 1726
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1726](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Methods**: `_generate`, `_call`

### Functions

#### `OutputType`

- **Type**: function
- **Description**: Get the output type for this `Runnable`.
- **Line**: 354
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:354](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`

#### `_call`

- **Type**: function
- **Description**: Simpler interface.
- **Line**: 1748
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1748](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_cleanup_llm_representation`

- **Type**: function
- **Description**: Remove non-serializable objects from a serialized object.
- **Line**: 1786
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1786](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `serialized`, `depth`

#### `_combine_llm_outputs`

- **Type**: function
- **Description**: Function: _combine_llm_outputs
- **Line**: 720
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:720](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `llm_outputs`

#### `_convert_cached_generations`

- **Type**: function
- **Description**: Convert cached Generation objects to ChatGeneration objects.

Handle case where cache contains Generation objects instead of
ChatGeneration objects. This can happen due to serialization/deserializatio
- **Line**: 723
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:723](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `cache_val`

#### `_convert_input`

- **Type**: function
- **Description**: Function: _convert_input
- **Line**: 358
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:358](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `model_input`

#### `_format_for_tracing`

- **Type**: function
- **Description**: Format messages for tracing in `on_chat_model_start`.

- Update image content blocks to OpenAI Chat Completions format (backward
compatibility).
- Add `type` key to content blocks that have a single k
- **Line**: 116
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:116](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `messages`

#### `_format_ls_structured_output`

- **Type**: function
- **Description**: Function: _format_ls_structured_output
- **Line**: 229
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:229](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `ls_structured_output_format`

#### `_gen_info_and_msg_metadata`

- **Type**: function
- **Description**: Function: _gen_info_and_msg_metadata
- **Line**: 1774
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1774](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `generation`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 1735
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1735](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_generate_response_from_error`

- **Type**: function
- **Description**: Function: _generate_response_from_error
- **Line**: 86
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:86](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `error`

#### `_generate_with_cache`

- **Type**: function
- **Description**: Function: _generate_with_cache
- **Line**: 1119
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1119](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_get_invocation_params`

- **Type**: function
- **Description**: Function: _get_invocation_params
- **Line**: 762
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:762](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `stop`

#### `_get_llm_string`

- **Type**: function
- **Description**: Function: _get_llm_string
- **Line**: 811
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:811](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `stop`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 771
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:771](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `stop`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of chat model.
- **Line**: 1478
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1478](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`

#### `_serialized`

- **Type**: function
- **Description**: Function: _serialized
- **Line**: 347
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:347](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`

#### `_should_stream`

- **Type**: function
- **Description**: Determine if a given model call should hit the streaming API.
- **Line**: 422
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:422](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Stream the output of the model.

Args:
    messages: The messages to generate from.
    stop: Optional list of stop words to use when generating.
    run_manager: Optional callback manager to use for 
- **Line**: 1402
- **Reference**: [libs/core/langchain_core/language_models/chat_models.py:1402](../libs/core/langchain_core/language_models/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Already`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `AnswerWithJustification`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Asked`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Backward`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Bail`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseCache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseRateLimiter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ChatPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Creating`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
