# Keywords: libs/core/langchain_core/messages/ai.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/ai.py`.

---

### Classs

#### `AIMessage`

- **Type**: class
- **Description**: Message from an AI.

An `AIMessage` is returned from a chat model as a response to a prompt.

This message represents the output of the model and consists of both
the raw output as returned by the mod
- **Line**: 153
- **Reference**: [libs/core/langchain_core/messages/ai.py:153](../libs/core/langchain_core/messages/ai_docs.md)
- **Methods**: `__init__`, `__init__`, `__init__`, `lc_attributes`, `content_blocks`, `_backwards_compat_tool_calls`, `pretty_repr`

#### `AIMessageChunk`

- **Type**: class
- **Description**: Message chunk from an AI (yielded when streaming).
- **Line**: 380
- **Reference**: [libs/core/langchain_core/messages/ai.py:380](../libs/core/langchain_core/messages/ai_docs.md)
- **Methods**: `lc_attributes`, `content_blocks`, `init_tool_calls`, `init_server_tool_calls`, `__add__`, `__add__`, `__add__`, `__add__`

#### `InputTokenDetails`

- **Type**: class
- **Description**: Breakdown of input token counts.

Does *not* need to sum to full input token count. Does *not* need to have all keys.

Example:
    ```python
    {
        "audio": 10,
        "cache_creation": 200,

- **Line**: 37
- **Reference**: [libs/core/langchain_core/messages/ai.py:37](../libs/core/langchain_core/messages/ai_docs.md)
- **Methods**: 

#### `OutputTokenDetails`

- **Type**: class
- **Description**: Breakdown of output token counts.

Does *not* need to sum to full output token count. Does *not* need to have all keys.

Example:
    ```python
    {
        "audio": 10,
        "reasoning": 200,
   
- **Line**: 73
- **Reference**: [libs/core/langchain_core/messages/ai.py:73](../libs/core/langchain_core/messages/ai_docs.md)
- **Methods**: 

#### `UsageMetadata`

- **Type**: class
- **Description**: Usage metadata for a message, such as token counts.

This is a standard representation of token usage that is consistent across models.

Example:
    ```python
    {
        "input_tokens": 350,
     
- **Line**: 103
- **Reference**: [libs/core/langchain_core/messages/ai.py:103](../libs/core/langchain_core/messages/ai_docs.md)
- **Methods**: 

### Functions

#### `__add__`

- **Type**: function
- **Description**: Function: __add__
- **Line**: 591
- **Reference**: [libs/core/langchain_core/messages/ai.py:591](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `self`, `other`

#### `__init__`

- **Type**: function
- **Description**: Initialize an `AIMessage`.

Specify `content` as positional arg or `content_blocks` for typing.

Args:
    content: The content of the message.
    content_blocks: Typed standard content.
    **kwargs
- **Line**: 191
- **Reference**: [libs/core/langchain_core/messages/ai.py:191](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `self`, `content`, `content_blocks`

#### `_backwards_compat_tool_calls`

- **Type**: function
- **Description**: Function: _backwards_compat_tool_calls
- **Line**: 295
- **Reference**: [libs/core/langchain_core/messages/ai.py:295](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `cls`, `values`

#### `_format_tool_args`

- **Type**: function
- **Description**: Function: _format_tool_args
- **Line**: 353
- **Reference**: [libs/core/langchain_core/messages/ai.py:353](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `tc`

#### `add_ai_message_chunks`

- **Type**: function
- **Description**: Add multiple `AIMessageChunk`s together.

Args:
    left: The first `AIMessageChunk`.
    *others: Other `AIMessageChunk`s to add.

Returns:
    The resulting `AIMessageChunk`.
- **Line**: 601
- **Reference**: [libs/core/langchain_core/messages/ai.py:601](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `left`

#### `add_chunk_to_invalid_tool_calls`

- **Type**: function
- **Description**: Function: add_chunk_to_invalid_tool_calls
- **Line**: 498
- **Reference**: [libs/core/langchain_core/messages/ai.py:498](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `chunk`

#### `add_usage`

- **Type**: function
- **Description**: Recursively add two UsageMetadata objects.

Example:
    ```python
    from langchain_core.messages.ai import add_usage

    left = UsageMetadata(
        input_tokens=5,
        output_tokens=0,
    
- **Line**: 685
- **Reference**: [libs/core/langchain_core/messages/ai.py:685](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `left`, `right`

#### `content_blocks`

- **Type**: function
- **Description**: Return standard, typed `ContentBlock` dicts from the message.
- **Line**: 408
- **Reference**: [libs/core/langchain_core/messages/ai.py:408](../libs/core/langchain_core/messages/ai_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `BaseMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Best`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Breakdown`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Calls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Count`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Includes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Insert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `InvalidToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `More`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Other`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/ai.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
