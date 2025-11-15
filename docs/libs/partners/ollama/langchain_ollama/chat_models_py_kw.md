# Keywords: libs/partners/ollama/langchain_ollama/chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/ollama/langchain_ollama/chat_models.py`.

---

### Classs

#### `ChatOllama`

- **Type**: class
- **Description**: Ollama chat model integration.

???+ note "Setup"

    Install `langchain-ollama` and download any models you want to use from ollama.

    ```bash
    ollama pull gpt-oss:20b
    pip install -U langc
- **Line**: 257
- **Reference**: [libs/partners/ollama/langchain_ollama/chat_models.py:257](../libs/partners/ollama/langchain_ollama/chat_models_docs.md)
- **Methods**: `_chat_params`, `_set_clients`, `_convert_messages_to_ollama_messages`, `_create_chat_stream`, `_chat_stream_with_aggregation`, `_get_ls_params`, `_generate`, `_iterate_over_stream`, `_stream`, `_llm_type`

### Functions

#### `_chat_params`

- **Type**: function
- **Description**: Assemble the parameters for a chat completion request.

Args:
    messages: List of LangChain messages to send to the model.
    stop: Optional list of stop tokens to use for this invocation.
    **kw
- **Line**: 717
- **Reference**: [libs/partners/ollama/langchain_ollama/chat_models.py:717](../libs/partners/ollama/langchain_ollama/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`

#### `_chat_stream_with_aggregation`

- **Type**: function
- **Description**: Function: _chat_stream_with_aggregation
- **Line**: 951
- **Reference**: [libs/partners/ollama/langchain_ollama/chat_models.py:951](../libs/partners/ollama/langchain_ollama/chat_models_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`, `verbose`

#### `_convert_messages_to_ollama_messages`

- **Type**: function
- **Description**: Convert a BaseMessage list to list of messages for Ollama to consume.

Args:
    messages: List of BaseMessage to convert.

Returns:
    List of messages in Ollama format.
- **Line**: 804
- **Reference**: [libs/partners/ollama/langchain_ollama/chat_models.py:804](../libs/partners/ollama/langchain_ollama/chat_models_docs.md)
- **Arguments**: `self`, `messages`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `AnswerWithJustification`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Assemble`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `AsyncClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Attaches`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Band`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `BaseModelV1`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Boolean`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Builds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Calling`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Combines`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Configures`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Controls`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `Disables`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
