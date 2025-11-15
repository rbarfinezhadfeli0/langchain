# Keywords: libs/core/langchain_core/messages/block_translators/langchain_v0.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/block_translators/langchain_v0.py`.

---

### Functions

#### `_convert_legacy_v0_content_block_to_v1`

- **Type**: function
- **Description**: Convert a LangChain v0 content block to v1 format.

Preserves unknown keys as extras to avoid data loss.

Returns the original block unchanged if it's not in v0 format.
- **Line**: 46
- **Reference**: [libs/core/langchain_core/messages/block_translators/langchain_v0.py:46](../libs/core/langchain_core/messages/block_translators/langchain_v0_docs.md)
- **Arguments**: `block`

#### `_convert_v0_multimodal_input_to_v1`

- **Type**: function
- **Description**: Convert v0 multimodal blocks to v1 format.

During the `content_blocks` parsing process, we wrap blocks not recognized as a v1
block as a `'non_standard'` block with the original block stored in the `
- **Line**: 8
- **Reference**: [libs/core/langchain_core/messages/block_translators/langchain_v0.py:8](../libs/core/langchain_core/messages/block_translators/langchain_v0_docs.md)
- **Arguments**: `content`

#### `_extract_v0_extras`

- **Type**: function
- **Description**: Extract unknown keys from v0 block to preserve as extras.

Args:
    block_dict: The original v0 block dictionary.
    known_keys: Set of keys known to be part of the v0 format for this block.

Return
- **Line**: 56
- **Reference**: [libs/core/langchain_core/messages/block_translators/langchain_v0.py:56](../libs/core/langchain_core/messages/block_translators/langchain_v0_docs.md)
- **Arguments**: `block_dict`, `known_keys`

### Imports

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

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `AudioContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `Derivations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `During`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `FileContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `Guard`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `ImageContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `PlainTextContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `Preserves`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `actually`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `attempts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `base64`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `block_dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `block_type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `claim`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `construct`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `content_blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `conversion`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `converted_block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `converted_blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `create_audio_block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `create_file_block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `create_image_block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `create_plaintext_block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/langchain_v0.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
