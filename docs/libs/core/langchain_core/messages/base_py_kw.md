# Keywords: libs/core/langchain_core/messages/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/base.py`.

---

### Classs

#### `BaseMessage`

- **Type**: class
- **Description**: Base abstract message class.

Messages are the inputs and outputs of a chat model.

Examples include [`HumanMessage`][langchain.messages.HumanMessage],
[`AIMessage`][langchain.messages.AIMessage], and
- **Line**: 93
- **Reference**: [libs/core/langchain_core/messages/base.py:93](../libs/core/langchain_core/messages/base_docs.md)
- **Methods**: `__init__`, `__init__`, `__init__`, `is_lc_serializable`, `get_lc_namespace`, `content_blocks`, `text`, `__add__`, `pretty_repr`, `pretty_print`

#### `BaseMessageChunk`

- **Type**: class
- **Description**: Message chunk, which can be concatenated with other Message chunks.
- **Line**: 375
- **Reference**: [libs/core/langchain_core/messages/base.py:375](../libs/core/langchain_core/messages/base_docs.md)
- **Methods**: `__add__`

#### `TextAccessor`

- **Type**: class
- **Description**: String-like object that supports both property and method access patterns.

Exists to maintain backward compatibility while transitioning from method-based to
property-based text access in message obj
- **Line**: 47
- **Reference**: [libs/core/langchain_core/messages/base.py:47](../libs/core/langchain_core/messages/base_docs.md)
- **Methods**: `__new__`, `__call__`

### Functions

#### `__add__`

- **Type**: function
- **Description**: Message chunks support concatenation with other message chunks.

This functionality is useful to combine message chunks yielded from
a streaming model into a complete message.

Args:
    other: Anothe
- **Line**: 378
- **Reference**: [libs/core/langchain_core/messages/base.py:378](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `self`, `other`

#### `__call__`

- **Type**: function
- **Description**: Enable method-style text access for backward compatibility.

This method exists solely to support legacy code that calls `.text()`
as a method. New code should use property access (`.text`) instead.


- **Line**: 68
- **Reference**: [libs/core/langchain_core/messages/base.py:68](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `self`

#### `__init__`

- **Type**: function
- **Description**: Initialize a `BaseMessage`.

Specify `content` as positional arg or `content_blocks` for typing.

Args:
    content: The contents of the message.
    content_blocks: Typed standard content.
    **kwar
- **Line**: 161
- **Reference**: [libs/core/langchain_core/messages/base.py:161](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `self`, `content`, `content_blocks`

#### `__new__`

- **Type**: function
- **Description**: Create new TextAccessor instance.
- **Line**: 64
- **Reference**: [libs/core/langchain_core/messages/base.py:64](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `cls`, `value`

#### `_extract_reasoning_from_additional_kwargs`

- **Type**: function
- **Description**: Extract `reasoning_content` from `additional_kwargs`.

Handles reasoning content stored in various formats:
- `additional_kwargs["reasoning_content"]` (string) - Ollama, DeepSeek, XAI, Groq

Args:
   
- **Line**: 24
- **Reference**: [libs/core/langchain_core/messages/base.py:24](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `message`

#### `content_blocks`

- **Type**: function
- **Description**: Load content blocks from the message content.

!!! version-added "Added in `langchain-core` 1.0.0"
- **Line**: 200
- **Reference**: [libs/core/langchain_core/messages/base.py:200](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "messages"]`
- **Line**: 191
- **Reference**: [libs/core/langchain_core/messages/base.py:191](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `cls`

#### `get_msg_title_repr`

- **Type**: function
- **Description**: Get a title representation for a message.

Args:
    title: The title.
    bold: Whether to bold the title.

Returns:
    The title representation.
- **Line**: 467
- **Reference**: [libs/core/langchain_core/messages/base.py:467](../libs/core/langchain_core/messages/base_docs.md)
- **Arguments**: `title`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `BaseMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Calling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Concatenate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `DeepSeek`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Enable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Exists`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Groq`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Guard`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Handles`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Legacy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Modern`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Needed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Ollama`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Plain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
