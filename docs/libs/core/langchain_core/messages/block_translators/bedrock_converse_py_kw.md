# Keywords: libs/core/langchain_core/messages/block_translators/bedrock_converse.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/block_translators/bedrock_converse.py`.

---

### Functions

#### `_bytes_to_b64_str`

- **Type**: function
- **Description**: Function: _bytes_to_b64_str
- **Line**: 11
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:11](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: `bytes_`

#### `_convert_citation_to_v1`

- **Type**: function
- **Description**: Function: _convert_citation_to_v1
- **Line**: 128
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:128](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: `citation`

#### `_convert_to_v1_from_converse`

- **Type**: function
- **Description**: Convert Bedrock Converse message content to v1 format.
- **Line**: 152
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:152](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: `message`

#### `_convert_to_v1_from_converse_input`

- **Type**: function
- **Description**: Convert Bedrock Converse format blocks to v1 format.

During the `content_blocks` parsing process, we wrap blocks not recognized as a v1
block as a `'non_standard'` block with the original block store
- **Line**: 33
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:33](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: `content`

#### `_iter_blocks`

- **Type**: function
- **Description**: Function: _iter_blocks
- **Line**: 165
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:165](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: 

#### `_populate_extras`

- **Type**: function
- **Description**: Mutate a block, populating extras.
- **Line**: 15
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:15](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: `standard_block`, `block`, `known_fields`

#### `_register_bedrock_converse_translator`

- **Type**: function
- **Description**: Register the Bedrock Converse translator with the central registry.

Run automatically when the module is imported.
- **Line**: 285
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:285](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: 

#### `translate_content`

- **Type**: function
- **Description**: Derive standard content blocks from a message with Bedrock Converse content.
- **Line**: 275
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:275](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: `message`

#### `translate_content_chunk`

- **Type**: function
- **Description**: Derive standard content blocks from a chunk with Bedrock Converse content.
- **Line**: 280
- **Reference**: [libs/core/langchain_core/messages/block_translators/bedrock_converse.py:280](../libs/core/langchain_core/messages/block_translators/bedrock_converse_docs.md)
- **Arguments**: `message`

### Imports

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.block_translators.register_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.register_translator

#### `langchain_core.messages.content`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.content

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Amazon`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Bedrock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Below`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Citation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `ContentBlocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Converse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Derivations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Derive`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `During`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `FileContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `ImageContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Isolated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Mutate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `NonStandardContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `PlainTextContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `ReasoningContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Register`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `TextContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `ToolCallChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `Updated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `above`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `although`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `application`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `attempts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `b64encode`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `bedrock_converse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `block_translators`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `block_type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/bedrock_converse.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
