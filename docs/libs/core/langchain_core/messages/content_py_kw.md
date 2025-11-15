# Keywords: libs/core/langchain_core/messages/content.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/content.py`.

---

### Classs

#### `AudioContentBlock`

- **Type**: class
- **Description**: Audio data.

!!! note "Factory function"
    `create_audio_block` may also be used as a factory to create an
    `AudioContentBlock`. Benefits include:
    * Automatic ID generation (when not provided
- **Line**: 599
- **Reference**: [libs/core/langchain_core/messages/content.py:599](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `Citation`

- **Type**: class
- **Description**: Annotation for citing data from a document.

!!! note
    `start`/`end` indices refer to the **response text**,
    not the source text. This means that the indices are relative to the model's
    res
- **Line**: 138
- **Reference**: [libs/core/langchain_core/messages/content.py:138](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `FileContentBlock`

- **Type**: class
- **Description**: File data that doesn't fit into other multimodal block types.

This block is intended for files that are not images, audio, or plaintext. For
example, it can be used for PDFs, Word documents, etc.

If
- **Line**: 709
- **Reference**: [libs/core/langchain_core/messages/content.py:709](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `ImageContentBlock`

- **Type**: class
- **Description**: Image data.

!!! note "Factory function"
    `create_image_block` may also be used as a factory to create a
    `ImageContentBlock`. Benefits include:

    * Automatic ID generation (when not provided
- **Line**: 503
- **Reference**: [libs/core/langchain_core/messages/content.py:503](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `InvalidToolCall`

- **Type**: class
- **Description**: Allowance for errors made by LLM.

Here we add an `error` key to surface errors made during generation
(e.g., invalid JSON arguments.)
- **Line**: 351
- **Reference**: [libs/core/langchain_core/messages/content.py:351](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `NonStandardAnnotation`

- **Type**: class
- **Description**: Provider-specific annotation format.
- **Line**: 196
- **Reference**: [libs/core/langchain_core/messages/content.py:196](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `NonStandardContentBlock`

- **Type**: class
- **Description**: Provider-specific content data.

This block contains data for which there is not yet a standard type.

The purpose of this block should be to simply hold a provider-specific payload.
If a provider's n
- **Line**: 769
- **Reference**: [libs/core/langchain_core/messages/content.py:769](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `PlainTextContentBlock`

- **Type**: class
- **Description**: Plaintext data (e.g., from a `.txt` or `.md` document).

!!! note
    A `PlainTextContentBlock` existed in `langchain-core<1.0.0`. Although the
    name has carried over, the structure has changed sig
- **Line**: 646
- **Reference**: [libs/core/langchain_core/messages/content.py:646](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `ReasoningContentBlock`

- **Type**: class
- **Description**: Reasoning output from a LLM.

!!! note "Factory function"
    `create_reasoning_block` may also be used as a factory to create a
    `ReasoningContentBlock`. Benefits include:

    * Automatic ID gene
- **Line**: 460
- **Reference**: [libs/core/langchain_core/messages/content.py:460](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `ServerToolCall`

- **Type**: class
- **Description**: Tool call that is executed server-side.

For example: code execution, web search, etc.
- **Line**: 388
- **Reference**: [libs/core/langchain_core/messages/content.py:388](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `ServerToolCallChunk`

- **Type**: class
- **Description**: A chunk of a server-side tool call (yielded when streaming).
- **Line**: 413
- **Reference**: [libs/core/langchain_core/messages/content.py:413](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `ServerToolResult`

- **Type**: class
- **Description**: Result of a server-side tool call.
- **Line**: 435
- **Reference**: [libs/core/langchain_core/messages/content.py:435](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `TextContentBlock`

- **Type**: class
- **Description**: Text output from a LLM.

This typically represents the main text content of a message, such as the response
from a language model or the text of a user message.

!!! note "Factory function"
    `creat
- **Line**: 220
- **Reference**: [libs/core/langchain_core/messages/content.py:220](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `ToolCall`

- **Type**: class
- **Description**: Represents an AI's request to call a tool.

Example:
    ```python
    {"name": "foo", "args": {"a": 1}, "id": "123"}
    ```

    This represents a request to call the tool named "foo" with arguments
- **Line**: 261
- **Reference**: [libs/core/langchain_core/messages/content.py:261](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `ToolCallChunk`

- **Type**: class
- **Description**: A chunk of a tool call (yielded when streaming).

When merging `ToolCallChunks` (e.g., via `AIMessageChunk.__add__`),
all string attributes are concatenated. Chunks are only merged if their
values of 
- **Line**: 306
- **Reference**: [libs/core/langchain_core/messages/content.py:306](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

#### `VideoContentBlock`

- **Type**: class
- **Description**: Video data.

!!! note "Factory function"
    `create_video_block` may also be used as a factory to create a
    `VideoContentBlock`. Benefits include:

    * Automatic ID generation (when not provided
- **Line**: 551
- **Reference**: [libs/core/langchain_core/messages/content.py:551](../libs/core/langchain_core/messages/content_docs.md)
- **Methods**: 

### Functions

#### `_get_data_content_block_types`

- **Type**: function
- **Description**: Get type literals from DataContentBlock union members dynamically.

Example: ("image", "video", "audio", "text-plain", "file")

Note that old style multimodal blocks type literals with new style block
- **Line**: 864
- **Reference**: [libs/core/langchain_core/messages/content.py:864](../libs/core/langchain_core/messages/content_docs.md)
- **Arguments**: 

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Accepts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Aliases`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Allowance`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Although`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Automatic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Base64`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Benefits`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Catch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Claude`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Consider`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `DataContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Different`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Direct`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Excerpt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Execution`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Extensibility`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Factory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `File`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Following`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Furthermore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Future`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Generated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `IANA`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Image`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `Index`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/content.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
