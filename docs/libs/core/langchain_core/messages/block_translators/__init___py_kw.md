# Keywords: libs/core/langchain_core/messages/block_translators/__init__.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/messages/block_translators/__init__.py`.

---

### Functions

#### `_register_translators`

- **Type**: function
- **Description**: Register all translators in langchain-core.

A unit test ensures all modules in `block_translators` are represented here.

For translators implemented outside langchain-core, they can be registered by
- **Line**: 73
- **Reference**: [libs/core/langchain_core/messages/block_translators/__init__.py:73](../libs/core/langchain_core/messages/block_translators/__init___docs.md)
- **Arguments**: 

#### `get_translator`

- **Type**: function
- **Description**: Get the translator functions for a provider.

Args:
    provider: The model provider name.

Returns:
    Dictionary with `'translate_content'` and `'translate_content_chunk'`
    functions, or None if
- **Line**: 57
- **Reference**: [libs/core/langchain_core/messages/block_translators/__init__.py:57](../libs/core/langchain_core/messages/block_translators/__init___docs.md)
- **Arguments**: `provider`

#### `register_translator`

- **Type**: function
- **Description**: Register content translators for a provider in `PROVIDER_TRANSLATORS`.

Args:
    provider: The model provider name (e.g. `'openai'`, `'anthropic'`).
    translate_content: Function to translate `AIMe
- **Line**: 39
- **Reference**: [libs/core/langchain_core/messages/block_translators/__init__.py:39](../libs/core/langchain_core/messages/block_translators/__init___docs.md)
- **Arguments**: `provider`, `translate_content`, `translate_content_chunk`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.block_translators.anthropic._register_anthropic_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.anthropic._register_anthropic_translator

#### `langchain_core.messages.block_translators.bedrock._register_bedrock_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.bedrock._register_bedrock_translator

#### `langchain_core.messages.block_translators.bedrock_converse._register_bedrock_converse_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.bedrock_converse._register_bedrock_converse_translator

#### `langchain_core.messages.block_translators.google_genai._register_google_genai_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.google_genai._register_google_genai_translator

#### `langchain_core.messages.block_translators.google_vertexai._register_google_vertexai_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.google_vertexai._register_google_vertexai_translator

#### `langchain_core.messages.block_translators.groq._register_groq_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.groq._register_groq_translator

#### `langchain_core.messages.block_translators.openai._register_openai_translator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.block_translators.openai._register_openai_translator

#### `langchain_core.messages.content`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.content

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Consequently`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `ContentBlock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Derivations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Provider`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Register`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `_register_anthropic_translator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `_register_bedrock_converse_translator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `_register_bedrock_translator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `_register_google_genai_translator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `_register_google_vertexai_translator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `_register_groq_translator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `_register_openai_translator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `bedrock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `bedrock_converse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `best`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `block_translators`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `content_blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `corresponding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `effort`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `ensures`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `fall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py

#### `first`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/messages/block_translators/__init__.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
