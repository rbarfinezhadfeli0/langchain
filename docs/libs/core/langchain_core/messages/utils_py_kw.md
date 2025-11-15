# Keywords: libs/core/langchain_core/messages/utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/utils.py`.

---

### Functions

#### `_bytes_to_b64_str`

- **Type**: function
- **Description**: Function: _bytes_to_b64_str
- **Line**: 1633
- **Reference**: [libs/core/langchain_core/messages/utils.py:1633](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `bytes_`

#### `_chunk_to_msg`

- **Type**: function
- **Description**: Function: _chunk_to_msg
- **Line**: 1596
- **Reference**: [libs/core/langchain_core/messages/utils.py:1596](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `chunk`

#### `_convert_to_message`

- **Type**: function
- **Description**: Instantiate a `Message` from a variety of message formats.

The message format can be one of the following:

- `BaseMessagePromptTemplate`
- `BaseMessage`
- 2-tuple of (role string, template); e.g., (
- **Line**: 307
- **Reference**: [libs/core/langchain_core/messages/utils.py:307](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `message`

#### `_convert_to_openai_tool_calls`

- **Type**: function
- **Description**: Function: _convert_to_openai_tool_calls
- **Line**: 1654
- **Reference**: [libs/core/langchain_core/messages/utils.py:1654](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `tool_calls`

#### `_create_message_from_message_type`

- **Type**: function
- **Description**: Create a message from a `Message` type and content string.

Args:
    message_type: (str) the type of the message (e.g., `'human'`, `'ai'`, etc.).
    content: (str) the content string.
    name: (str
- **Line**: 216
- **Reference**: [libs/core/langchain_core/messages/utils.py:216](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `message_type`, `content`, `name`, `tool_call_id`, `tool_calls`, `id`

#### `_default_text_splitter`

- **Type**: function
- **Description**: Function: _default_text_splitter
- **Line**: 1617
- **Reference**: [libs/core/langchain_core/messages/utils.py:1617](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `text`

#### `_first_max_tokens`

- **Type**: function
- **Description**: Function: _first_max_tokens
- **Line**: 1398
- **Reference**: [libs/core/langchain_core/messages/utils.py:1398](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `messages`

#### `_get_message_openai_role`

- **Type**: function
- **Description**: Function: _get_message_openai_role
- **Line**: 1637
- **Reference**: [libs/core/langchain_core/messages/utils.py:1637](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `message`

#### `_get_type`

- **Type**: function
- **Description**: Get the type associated with the object for serialization purposes.
- **Line**: 61
- **Reference**: [libs/core/langchain_core/messages/utils.py:61](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `v`

#### `_is_message_type`

- **Type**: function
- **Description**: Function: _is_message_type
- **Line**: 1622
- **Reference**: [libs/core/langchain_core/messages/utils.py:1622](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `message`, `type_`

#### `_last_max_tokens`

- **Type**: function
- **Description**: Function: _last_max_tokens
- **Line**: 1514
- **Reference**: [libs/core/langchain_core/messages/utils.py:1514](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `messages`

#### `_message_from_dict`

- **Type**: function
- **Description**: Function: _message_from_dict
- **Line**: 145
- **Reference**: [libs/core/langchain_core/messages/utils.py:145](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `message`

#### `_msg_to_chunk`

- **Type**: function
- **Description**: Function: _msg_to_chunk
- **Line**: 1580
- **Reference**: [libs/core/langchain_core/messages/utils.py:1580](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `message`

#### `_runnable_support`

- **Type**: function
- **Description**: Function: _runnable_support
- **Line**: 387
- **Reference**: [libs/core/langchain_core/messages/utils.py:387](../libs/core/langchain_core/messages/utils_docs.md)
- **Arguments**: `func`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Approximate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `BaseMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `BaseMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Bedrock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Binary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `ChatMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Converse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Discriminator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Enabled`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `English`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `ErrorCode`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `FIRST`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `FunctionMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Generating`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Good`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Hmmm`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py

#### `HumanMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
