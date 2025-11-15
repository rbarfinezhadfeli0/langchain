# Keywords: libs/partners/openai/langchain_openai/chat_models/_compat.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/langchain_openai/chat_models/_compat.py`.

---

### Functions

#### `_consolidate_calls`

- **Type**: function
- **Description**: Generator that walks through *items* and, whenever it meets the pair.

    {"type": "server_tool_call", "name": "web_search", "id": X, ...}
    {"type": "server_tool_result", "id": X}

merges them int
- **Line**: 262
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/_compat.py:262](../libs/partners/openai/langchain_openai/chat_models/_compat_docs.md)
- **Arguments**: `items`

#### `_convert_annotation_from_v1`

- **Type**: function
- **Description**: Convert a v1 `Annotation` to the v0.3 format (for Responses API).
- **Line**: 176
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/_compat.py:176](../libs/partners/openai/langchain_openai/chat_models/_compat_docs.md)
- **Arguments**: `annotation`

#### `_convert_from_v1_to_chat_completions`

- **Type**: function
- **Description**: Convert a v1 message to the Chat Completions format.
- **Line**: 154
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/_compat.py:154](../libs/partners/openai/langchain_openai/chat_models/_compat_docs.md)
- **Arguments**: `message`

#### `_convert_from_v1_to_responses`

- **Type**: function
- **Description**: Function: _convert_from_v1_to_responses
- **Line**: 403
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/_compat.py:403](../libs/partners/openai/langchain_openai/chat_models/_compat_docs.md)
- **Arguments**: `content`, `tool_calls`

#### `_convert_to_v03_ai_message`

- **Type**: function
- **Description**: Mutate an `AIMessage` to the old-style v0.3 format.
- **Line**: 81
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/_compat.py:81](../libs/partners/openai/langchain_openai/chat_models/_compat_docs.md)
- **Arguments**: `message`, `has_reasoning`

#### `_implode_reasoning_blocks`

- **Type**: function
- **Description**: Function: _implode_reasoning_blocks
- **Line**: 211
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/_compat.py:211](../libs/partners/openai/langchain_openai/chat_models/_compat_docs.md)
- **Arguments**: `blocks`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.content`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.content

#### `langchain_core.messages.is_data_content_block`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.is_data_content_block

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `BadRequestError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Converts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Drop`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Mutate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Need`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Reasoning`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Responses`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Skip`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `StopIteration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Store`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Strip`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `Supported`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `There`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `__openai_function_call_ids__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `accommodates`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `ahead`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `applicable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `approval_id`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `approval_request_id`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `assist`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/_compat.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
