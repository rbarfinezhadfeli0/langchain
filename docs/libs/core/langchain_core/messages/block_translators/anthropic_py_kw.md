# Keywords: libs/core/langchain_core/messages/block_translators/anthropic.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/block_translators/anthropic.py`.

---

### Functions

#### `_convert_citation_to_v1`

- **Type**: function
- **Description**: Function: _convert_citation_to_v1
- **Line**: 142
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:142](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: `citation`

#### `_convert_to_v1_from_anthropic`

- **Type**: function
- **Description**: Convert Anthropic message content to v1 format.
- **Line**: 200
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:200](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: `message`

#### `_convert_to_v1_from_anthropic_input`

- **Type**: function
- **Description**: Convert Anthropic format blocks to v1 format.

During the `content_blocks` parsing process, we wrap blocks not recognized as a v1
block as a `'non_standard'` block with the original block stored in th
- **Line**: 29
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:29](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: `content`

#### `_iter_blocks`

- **Type**: function
- **Description**: Function: _iter_blocks
- **Line**: 207
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:207](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: 

#### `_populate_extras`

- **Type**: function
- **Description**: Mutate a block, populating extras.
- **Line**: 11
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:11](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: `standard_block`, `block`, `known_fields`

#### `_register_anthropic_translator`

- **Type**: function
- **Description**: Register the Anthropic translator with the central registry.

Run automatically when the module is imported.
- **Line**: 458
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:458](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: 

#### `translate_content`

- **Type**: function
- **Description**: Derive standard content blocks from a message with Anthropic content.
- **Line**: 448
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:448](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: `message`

#### `translate_content_chunk`

- **Type**: function
- **Description**: Derive standard content blocks from a message chunk with Anthropic content.
- **Line**: 453
- **Reference**: [libs/core/langchain_core/messages/block_translators/anthropic.py:453](../libs/core/langchain_core/messages/block_translators/anthropic_docs.md)
- **Arguments**: `message`

### Imports

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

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

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Below`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Citation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ContentBlocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Derivations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Derive`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `During`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `FileContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ImageContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Isolated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Mutate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `NonStandardContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `PlainTextContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ReasoningContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Register`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ServerToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ServerToolCallChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ServerToolResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `TextContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `ToolCallChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `Updated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `_tool_result`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `above`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `although`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `attempts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `base64`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `block_translators`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py

#### `block_type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/anthropic.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
