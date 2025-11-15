# Keywords: libs/core/langchain_core/outputs/generation.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/outputs/generation.py`.

---

### Classs

#### `Generation`

- **Type**: class
- **Description**: A single text generation output.

Generation represents the response from an "old-fashioned" LLM (string-in,
string-out) that generates regular text (not chat messages).

This model is used internally
- **Line**: 11
- **Reference**: [libs/core/langchain_core/outputs/generation.py:11](../libs/core/langchain_core/outputs/generation_docs.md)
- **Methods**: `is_lc_serializable`, `get_lc_namespace`

#### `GenerationChunk`

- **Type**: class
- **Description**: `GenerationChunk`, which can be concatenated with other Generation chunks.
- **Line**: 55
- **Reference**: [libs/core/langchain_core/outputs/generation.py:55](../libs/core/langchain_core/outputs/generation_docs.md)
- **Methods**: `__add__`

### Functions

#### `__add__`

- **Type**: function
- **Description**: Concatenate two `GenerationChunk`s.

Args:
    other: Another `GenerationChunk` to concatenate with.

Raises:
    TypeError: If other is not a `GenerationChunk`.

Returns:
    A new `GenerationChunk` 
- **Line**: 58
- **Reference**: [libs/core/langchain_core/outputs/generation.py:58](../libs/core/langchain_core/outputs/generation_docs.md)
- **Arguments**: `self`, `other`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "output"]`
- **Line**: 46
- **Reference**: [libs/core/langchain_core/outputs/generation.py:46](../libs/core/langchain_core/outputs/generation_docs.md)
- **Arguments**: `cls`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 41
- **Reference**: [libs/core/langchain_core/outputs/generation.py:41](../libs/core/langchain_core/outputs/generation_docs.md)
- **Arguments**: `cls`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.load.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.Serializable

#### `langchain_core.utils._merge.merge_dicts`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils._merge.merge_dicts

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Concatenate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Generated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `_merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `concatenate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `concatenated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `eventually`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `exclusively`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `fashioned`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `finishing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `general`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `generates`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `generation_info`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `include`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `information`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `interfaces`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `internally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/generation.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
