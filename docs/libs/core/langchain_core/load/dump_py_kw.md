# Keywords: libs/core/langchain_core/load/dump.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/load/dump.py`.

---

### Functions

#### `_dump_pydantic_models`

- **Type**: function
- **Description**: Function: _dump_pydantic_models
- **Line**: 27
- **Reference**: [libs/core/langchain_core/load/dump.py:27](../libs/core/langchain_core/load/dump_docs.md)
- **Arguments**: `obj`

#### `default`

- **Type**: function
- **Description**: Return a default value for an object.

Args:
    obj: The object to serialize to json if it is a Serializable object.

Returns:
    A JSON serializable object or a SerializedNotImplemented object.
- **Line**: 13
- **Reference**: [libs/core/langchain_core/load/dump.py:13](../libs/core/langchain_core/load/dump_docs.md)
- **Arguments**: `obj`

#### `dumpd`

- **Type**: function
- **Description**: Return a dict representation of an object.

Args:
    obj: The object to dump.

Returns:
    Dictionary that can be serialized to json using `json.dumps`.
- **Line**: 71
- **Reference**: [libs/core/langchain_core/load/dump.py:71](../libs/core/langchain_core/load/dump_docs.md)
- **Arguments**: `obj`

#### `dumps`

- **Type**: function
- **Description**: Return a JSON string representation of an object.

Args:
    obj: The object to dump.
    pretty: Whether to pretty print the json. If `True`, the json will be
        indented with 2 spaces (if no in
- **Line**: 40
- **Reference**: [libs/core/langchain_core/load/dump.py:40](../libs/core/langchain_core/load/dump_docs.md)
- **Arguments**: `obj`

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.load.serializable.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.serializable.Serializable

#### `langchain_core.load.serializable.to_json_not_implemented`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.serializable.to_json_not_implemented

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Dump`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `SerializedNotImplemented`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Unfortunately`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `could`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `deep`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `dump`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `efficient`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `first`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `indent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `indented`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `kwarg`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `loads`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `model_copy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `model_dump`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `obj_copy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py

#### `object`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/load/dump.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
