# Keywords: libs/core/langchain_core/messages/block_translators/google_genai.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/block_translators/google_genai.py`.

---

### Functions

#### `_bytes_to_b64_str`

- **Type**: function
- **Description**: Convert bytes to base64 encoded string.
- **Line**: 13
- **Reference**: [libs/core/langchain_core/messages/block_translators/google_genai.py:13](../libs/core/langchain_core/messages/block_translators/google_genai_docs.md)
- **Arguments**: `bytes_`

#### `_convert_to_v1_from_genai`

- **Type**: function
- **Description**: Convert Google GenAI message content to v1 format.

Calling `.content_blocks` on an `AIMessage` where `response_metadata.model_provider`
is set to `'google_genai'` will invoke this function to parse t
- **Line**: 277
- **Reference**: [libs/core/langchain_core/messages/block_translators/google_genai.py:277](../libs/core/langchain_core/messages/block_translators/google_genai_docs.md)
- **Arguments**: `message`

#### `_convert_to_v1_from_genai_input`

- **Type**: function
- **Description**: Convert Google GenAI format blocks to v1 format.

Called when message isn't an `AIMessage` or `model_provider` isn't set on
`response_metadata`.

During the `content_blocks` parsing process, we wrap b
- **Line**: 100
- **Reference**: [libs/core/langchain_core/messages/block_translators/google_genai.py:100](../libs/core/langchain_core/messages/block_translators/google_genai_docs.md)
- **Arguments**: `content`

#### `_iter_blocks`

- **Type**: function
- **Description**: Function: _iter_blocks
- **Line**: 122
- **Reference**: [libs/core/langchain_core/messages/block_translators/google_genai.py:122](../libs/core/langchain_core/messages/block_translators/google_genai_docs.md)
- **Arguments**: 

#### `_register_google_genai_translator`

- **Type**: function
- **Description**: Register the Google (GenAI) translator with the central registry.

Run automatically when the module is imported.
- **Line**: 520
- **Reference**: [libs/core/langchain_core/messages/block_translators/google_genai.py:520](../libs/core/langchain_core/messages/block_translators/google_genai_docs.md)
- **Arguments**: 

### Imports

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `filetype`

- **Type**: import
- **Description**: Imported module or function: filetype

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Assume`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `AudioContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Called`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Calling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Citation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Citations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `ContentBlocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Derivations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Derive`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `During`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Euro`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `FileContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `FileData`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `GenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Google`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Guess`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Handling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Image`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `ImageContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `MIME`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `PlainTextContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Preserve`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `ReasoningContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Register`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Results`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `ServerToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `ServerToolResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py

#### `Spain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/google_genai.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
