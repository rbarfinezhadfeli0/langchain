# Keywords: libs/partners/prompty/langchain_prompty/parsers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/prompty/langchain_prompty/parsers.py`.

---

### Classs

#### `PromptyChatParser`

- **Type**: class
- **Description**: Parse a chat prompt into a list of messages.
- **Line**: 32
- **Reference**: [libs/partners/prompty/langchain_prompty/parsers.py:32](../libs/partners/prompty/langchain_prompty/parsers_docs.md)
- **Methods**: `__init__`, `inline_image`, `parse_content`, `invoke`

#### `RoleMap`

- **Type**: class
- **Description**: Class definition: RoleMap
- **Line**: 16
- **Reference**: [libs/partners/prompty/langchain_prompty/parsers.py:16](../libs/partners/prompty/langchain_prompty/parsers_docs.md)
- **Methods**: `get_message_class`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 35
- **Reference**: [libs/partners/prompty/langchain_prompty/parsers.py:35](../libs/partners/prompty/langchain_prompty/parsers_docs.md)
- **Arguments**: `self`, `prompty`

#### `get_message_class`

- **Type**: function
- **Description**: Function: get_message_class
- **Line**: 28
- **Reference**: [libs/partners/prompty/langchain_prompty/parsers.py:28](../libs/partners/prompty/langchain_prompty/parsers_docs.md)
- **Arguments**: `cls`, `role`

#### `inline_image`

- **Type**: function
- **Description**: Function: inline_image
- **Line**: 40
- **Reference**: [libs/partners/prompty/langchain_prompty/parsers.py:40](../libs/partners/prompty/langchain_prompty/parsers_docs.md)
- **Arguments**: `self`, `image_item`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 103
- **Reference**: [libs/partners/prompty/langchain_prompty/parsers.py:103](../libs/partners/prompty/langchain_prompty/parsers_docs.md)
- **Arguments**: `self`, `data`

#### `parse_content`

- **Type**: function
- **Description**: for parsing inline images
- **Line**: 62
- **Reference**: [libs/partners/prompty/langchain_prompty/parsers.py:62](../libs/partners/prompty/langchain_prompty/parsers_docs.md)
- **Arguments**: `self`, `content`

### Imports

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

#### `core.Invoker`

- **Type**: import
- **Description**: Imported module or function: core.Invoker

#### `core.Prompty`

- **Type**: import
- **Description**: Imported module or function: core.Prompty

#### `core.SimpleModel`

- **Type**: import
- **Description**: Imported module or function: core.SimpleModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.FunctionMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.FunctionMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `Invoker`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `MULTILINE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `Prompty`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `ROLES`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `SimpleModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `b64encode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `base64_image`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `content_chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `content_items`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `current_chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `currently`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `decode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `encode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `encoded`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `entry`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `expression`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `filename`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `findall`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `flags`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `http`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py

#### `human`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/parsers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
