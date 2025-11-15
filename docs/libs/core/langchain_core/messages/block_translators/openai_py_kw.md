# Keywords: libs/core/langchain_core/messages/block_translators/openai.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/block_translators/openai.py`.

---

### Functions

#### `_convert_annotation_to_v1`

- **Type**: function
- **Description**: Function: _convert_annotation_to_v1
- **Line**: 537
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:537](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `annotation`

#### `_convert_from_v03_ai_message`

- **Type**: function
- **Description**: Convert v0 AIMessage into `output_version="responses/v1"` format.
- **Line**: 266
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:266](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `message`

#### `_convert_from_v1_to_chat_completions`

- **Type**: function
- **Description**: Convert a v1 message to the Chat Completions format.
- **Line**: 241
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:241](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `message`

#### `_convert_openai_format_to_data_block`

- **Type**: function
- **Description**: Convert OpenAI image/audio/file content block to respective v1 multimodal block.

We expect that the incoming block is verified to be in OpenAI Chat Completions
format.

If parsing fails, passes block
- **Line**: 403
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:403](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `block`

#### `_convert_to_v1_from_chat_completions`

- **Type**: function
- **Description**: Mutate a Chat Completions message to v1 format.
- **Line**: 130
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:130](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `message`

#### `_convert_to_v1_from_chat_completions_chunk`

- **Type**: function
- **Description**: Mutate a Chat Completions chunk to v1 format.
- **Line**: 204
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:204](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `chunk`

#### `_convert_to_v1_from_chat_completions_input`

- **Type**: function
- **Description**: Convert OpenAI Chat Completions format blocks to v1 format.

During the `content_blocks` parsing process, we wrap blocks not recognized as a v1
block as a `'non_standard'` block with the original bloc
- **Line**: 154
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:154](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `content`

#### `_convert_to_v1_from_responses`

- **Type**: function
- **Description**: Convert a Responses message to v1 format.
- **Line**: 632
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:632](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `message`

#### `_explode_reasoning`

- **Type**: function
- **Description**: Function: _explode_reasoning
- **Line**: 590
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:590](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `block`

#### `_extract_extras`

- **Type**: function
- **Description**: Extract unknown keys from block to preserve as extras.
- **Line**: 421
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:421](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `block_dict`, `known_keys`

#### `_iter_blocks`

- **Type**: function
- **Description**: Function: _iter_blocks
- **Line**: 635
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:635](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: 

#### `_register_openai_translator`

- **Type**: function
- **Description**: Register the OpenAI translator with the central registry.

Run automatically when the module is imported.
- **Line**: 999
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:999](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: 

#### `convert_to_openai_data_block`

- **Type**: function
- **Description**: Format standard data content block to format expected by OpenAI.

"Standard data content block" can include old-style LangChain v0 blocks
(URLContentBlock, Base64ContentBlock, IDContentBlock) or new o
- **Line**: 46
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:46](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `block`, `api`

#### `convert_to_openai_image_block`

- **Type**: function
- **Description**: Convert `ImageContentBlock` to format expected by OpenAI Chat Completions.
- **Line**: 21
- **Reference**: [libs/core/langchain_core/messages/block_translators/openai.py:21](../libs/core/langchain_core/messages/block_translators/openai_docs.md)
- **Arguments**: `block`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `AIMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `AudioContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Backward`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Base64CB`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Base64ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Citation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Common`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `ContentBlocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Derivations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Derive`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `During`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Escape`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Even`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `File`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `FileContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `IDCB`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `IDContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Image`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `ImageContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Intentionally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `InvalidToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Isolated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Mappings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `Mutate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py

#### `NonStandardAnnotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/openai.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
