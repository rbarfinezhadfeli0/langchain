# Keywords: libs/core/langchain_core/language_models/_utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/language_models/_utils.py`.

---

### Classs

#### `ParsedDataUri`

- **Type**: class
- **Description**: Class definition: ParsedDataUri
- **Line**: 83
- **Reference**: [libs/core/langchain_core/language_models/_utils.py:83](../libs/core/langchain_core/language_models/_utils_docs.md)
- **Methods**: 

### Functions

#### `_ensure_message_copy`

- **Type**: function
- **Description**: Create a copy of the message if it hasn't been copied yet.
- **Line**: 294
- **Reference**: [libs/core/langchain_core/language_models/_utils.py:294](../libs/core/langchain_core/language_models/_utils_docs.md)
- **Arguments**: `message`, `formatted_message`

#### `_normalize_messages`

- **Type**: function
- **Description**: Normalize message formats to LangChain v1 standard content blocks.

Chat models already implement support for:
- Images in OpenAI Chat Completions format
    These will be passed through unchanged
- L
- **Line**: 124
- **Reference**: [libs/core/langchain_core/language_models/_utils.py:124](../libs/core/langchain_core/language_models/_utils_docs.md)
- **Arguments**: `messages`

#### `_parse_data_uri`

- **Type**: function
- **Description**: Parse a data URI into its components.

If parsing fails, return `None`. If either MIME type or data is missing, return
`None`.

Example:
    ```python
    data_uri = "data:image/jpeg;base64,/9j/4AAQSk
- **Line**: 89
- **Reference**: [libs/core/langchain_core/language_models/_utils.py:89](../libs/core/langchain_core/language_models/_utils_docs.md)
- **Arguments**: `uri`

#### `_update_content_block`

- **Type**: function
- **Description**: Update a content block at the given index, handling type issues.
- **Line**: 303
- **Reference**: [libs/core/langchain_core/language_models/_utils.py:303](../libs/core/langchain_core/language_models/_utils_docs.md)
- **Arguments**: `formatted_message`, `idx`, `new_block`

#### `_update_message_content_to_blocks`

- **Type**: function
- **Description**: Function: _update_message_content_to_blocks
- **Line**: 317
- **Reference**: [libs/core/langchain_core/language_models/_utils.py:317](../libs/core/langchain_core/language_models/_utils_docs.md)
- **Arguments**: `message`, `output_version`

#### `is_openai_data_block`

- **Type**: function
- **Description**: Check whether a block contains multimodal data in OpenAI Chat Completions format.

Supports both data and ID-style blocks (e.g. `'file_data'` and `'file_id'`)

If additional keys are present, they are
- **Line**: 17
- **Reference**: [libs/core/langchain_core/language_models/_utils.py:17](../libs/core/langchain_core/language_models/_utils_docs.md)
- **Arguments**: `block`, `filter_`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.block_translators.langchain_v0._convert_legacy_v0_content_block_to_v1`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.langchain_v0._convert_legacy_v0_content_block_to_v1

#### `langchain_core.messages.block_translators.openai._convert_openai_format_to_data_block`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.openai._convert_openai_format_to_data_block

#### `langchain_core.messages.content.ContentBlock`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.content.ContentBlock

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Base64ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Discriminate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `FILENAME`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Files`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `IDContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Images`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `MIME`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Normalize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `PlainTextContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Required`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Schemas`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Shallow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Supported`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Supports`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `URLContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/_utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
