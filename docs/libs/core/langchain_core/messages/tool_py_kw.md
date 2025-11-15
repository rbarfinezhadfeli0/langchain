# Keywords: libs/core/langchain_core/messages/tool.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/tool.py`.

---

### Classs

#### `ToolCall`

- **Type**: class
- **Description**: Represents an AI's request to call a tool.

Example:
    ```python
    {"name": "foo", "args": {"a": 1}, "id": "123"}
    ```

    This represents a request to call the tool named `'foo'` with argumen
- **Line**: 205
- **Reference**: [libs/core/langchain_core/messages/tool.py:205](../libs/core/langchain_core/messages/tool_docs.md)
- **Methods**: 

#### `ToolCallChunk`

- **Type**: class
- **Description**: A chunk of a tool call (yielded when streaming).

When merging `ToolCallChunk`s (e.g., via `AIMessageChunk.__add__`),
all string attributes are concatenated. Chunks are only merged if their
values of 
- **Line**: 251
- **Reference**: [libs/core/langchain_core/messages/tool.py:251](../libs/core/langchain_core/messages/tool_docs.md)
- **Methods**: 

#### `ToolMessage`

- **Type**: class
- **Description**: Message for passing the result of executing a tool back to a model.

`ToolMessage` objects contain the result of a tool invocation. Typically, the result
is encoded inside the `content` field.

Exampl
- **Line**: 26
- **Reference**: [libs/core/langchain_core/messages/tool.py:26](../libs/core/langchain_core/messages/tool_docs.md)
- **Methods**: `coerce_args`, `__init__`, `__init__`, `__init__`

#### `ToolMessageChunk`

- **Type**: class
- **Description**: Tool Message chunk.
- **Line**: 173
- **Reference**: [libs/core/langchain_core/messages/tool.py:173](../libs/core/langchain_core/messages/tool_docs.md)
- **Methods**: `__add__`

#### `ToolOutputMixin`

- **Type**: class
- **Description**: Mixin for objects that tools can return directly.

If a custom BaseTool is invoked with a `ToolCall` and the output of custom code is
not an instance of `ToolOutputMixin`, the output will automaticall
- **Line**: 16
- **Reference**: [libs/core/langchain_core/messages/tool.py:16](../libs/core/langchain_core/messages/tool_docs.md)
- **Methods**: 

### Functions

#### `__add__`

- **Type**: function
- **Description**: Function: __add__
- **Line**: 182
- **Reference**: [libs/core/langchain_core/messages/tool.py:182](../libs/core/langchain_core/messages/tool_docs.md)
- **Arguments**: `self`, `other`

#### `__init__`

- **Type**: function
- **Description**: Initialize a `ToolMessage`.

Specify `content` as positional arg or `content_blocks` for typing.

Args:
    content: The contents of the message.
    content_blocks: Typed standard content.
    **kwar
- **Line**: 149
- **Reference**: [libs/core/langchain_core/messages/tool.py:149](../libs/core/langchain_core/messages/tool_docs.md)
- **Arguments**: `self`, `content`, `content_blocks`

#### `_merge_status`

- **Type**: function
- **Description**: Function: _merge_status
- **Line**: 391
- **Reference**: [libs/core/langchain_core/messages/tool.py:391](../libs/core/langchain_core/messages/tool_docs.md)
- **Arguments**: `left`, `right`

#### `coerce_args`

- **Type**: function
- **Description**: Coerce the model arguments to the correct types.

Args:
    values: The model arguments.
- **Line**: 91
- **Reference**: [libs/core/langchain_core/messages/tool.py:91](../libs/core/langchain_core/messages/tool_docs.md)
- **Arguments**: `cls`, `values`

#### `default_tool_chunk_parser`

- **Type**: function
- **Description**: Best-effort parsing of tool chunks.

Args:
    raw_tool_calls: List of raw tool call dicts to parse.

Returns:
    List of parsed ToolCallChunk objects.
- **Line**: 364
- **Reference**: [libs/core/langchain_core/messages/tool.py:364](../libs/core/langchain_core/messages/tool_docs.md)
- **Arguments**: `raw_tool_calls`

#### `default_tool_parser`

- **Type**: function
- **Description**: Best-effort parsing of tools.

Args:
    raw_tool_calls: List of raw tool call dicts to parse.

Returns:
    A list of tool calls and invalid tool calls.
- **Line**: 327
- **Reference**: [libs/core/langchain_core/messages/tool.py:327](../libs/core/langchain_core/messages/tool_docs.md)
- **Arguments**: `raw_tool_calls`

#### `invalid_tool_call`

- **Type**: function
- **Description**: Create an invalid tool call.

Args:
    name: The name of the tool to be called.
    args: The arguments to the tool call.
    id: An identifier associated with the tool call.
    error: An error mess
- **Line**: 304
- **Reference**: [libs/core/langchain_core/messages/tool.py:304](../libs/core/langchain_core/messages/tool_docs.md)
- **Arguments**: 

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.messages.base.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.base.BaseMessage

#### `langchain_core.messages.base.BaseMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.base.BaseMessageChunk

#### `langchain_core.messages.base.merge_content`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.base.merge_content

#### `langchain_core.messages.content`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.content

#### `langchain_core.messages.content.InvalidToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.content.InvalidToolCall

#### `langchain_core.utils._merge.merge_dicts`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils._merge.merge_dicts

#### `langchain_core.utils._merge.merge_obj`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils._merge.merge_obj

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Artifact`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Best`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Coerce`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `From`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `InvalidToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `MEOW`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Mixin`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Represents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Specify`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Status`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `ToolMessageChunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Typed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Typically`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `_merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/tool.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
