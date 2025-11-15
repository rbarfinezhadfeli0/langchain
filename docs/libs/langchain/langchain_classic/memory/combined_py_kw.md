# Keywords: libs/langchain/langchain_classic/memory/combined.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/combined.py`.

---

### Classs

#### `CombinedMemory`

- **Type**: class
- **Description**: Combining multiple memories' data together.
- **Line**: 10
- **Reference**: [libs/langchain/langchain_classic/memory/combined.py:10](../libs/langchain/langchain_classic/memory/combined_docs.md)
- **Methods**: `_check_repeated_memory_variable`, `check_input_key`, `memory_variables`, `load_memory_variables`, `save_context`, `clear`

### Functions

#### `_check_repeated_memory_variable`

- **Type**: function
- **Description**: Function: _check_repeated_memory_variable
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/memory/combined.py:18](../libs/langchain/langchain_classic/memory/combined_docs.md)
- **Arguments**: `cls`, `value`

#### `check_input_key`

- **Type**: function
- **Description**: Check that if memories are of type BaseChatMemory that input keys exist.
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/memory/combined.py:37](../libs/langchain/langchain_classic/memory/combined_docs.md)
- **Arguments**: `cls`, `value`

#### `clear`

- **Type**: function
- **Description**: Clear context from this session for every memory.
- **Line**: 82
- **Reference**: [libs/langchain/langchain_classic/memory/combined.py:82](../libs/langchain/langchain_classic/memory/combined_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Load all vars from sub-memories.
- **Line**: 61
- **Reference**: [libs/langchain/langchain_classic/memory/combined.py:61](../libs/langchain/langchain_classic/memory/combined_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: All the memory variables that this instance provides.
- **Line**: 50
- **Reference**: [libs/langchain/langchain_classic/memory/combined.py:50](../libs/langchain/langchain_classic/memory/combined_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this session for every memory.
- **Line**: 76
- **Reference**: [libs/langchain/langchain_classic/memory/combined.py:76](../libs/langchain/langchain_classic/memory/combined_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

### Imports

#### `langchain_classic.base_memory.BaseMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.base_memory.BaseMemory

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `pydantic.field_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.field_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `warnings`

- **Type**: import
- **Description**: Imported module or function: warnings

### Identifiers

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `Collected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `Combining`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `accessed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `all_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `base_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `every`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `exist`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `extend`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `field_validator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `input_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `instance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `intersection`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `items`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `known`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `linked`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `memories`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `memory_data`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `object`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `outputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `overlap`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py

#### `provides`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/combined.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
