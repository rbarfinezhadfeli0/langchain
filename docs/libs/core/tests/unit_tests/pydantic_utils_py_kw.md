# Keywords: libs/core/tests/unit_tests/pydantic_utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/pydantic_utils.py`.

---

### Functions

#### `_normalize_schema`

- **Type**: function
- **Description**: Generate a schema and normalize it.

This will collapse single element allOfs into $ref.

For example,

'obj': {'allOf': [{'$ref': '#/$defs/obj'}]

to:

'obj': {'$ref': '#/$defs/obj'}

Args:
    obj: 
- **Line**: 128
- **Reference**: [libs/core/tests/unit_tests/pydantic_utils.py:128](../libs/core/tests/unit_tests/pydantic_utils_docs.md)
- **Arguments**: `obj`

#### `_remove_additionalproperties`

- **Type**: function
- **Description**: Remove `"additionalProperties": True` from dicts in the schema.

Pydantic 2.11 and later versions include `"additionalProperties": True` when
generating JSON schemas for dict properties with `Any` or 
- **Line**: 101
- **Reference**: [libs/core/tests/unit_tests/pydantic_utils.py:101](../libs/core/tests/unit_tests/pydantic_utils_docs.md)
- **Arguments**: `schema`

#### `_remove_enum`

- **Type**: function
- **Description**: Remove the description from enums.
- **Line**: 60
- **Reference**: [libs/core/tests/unit_tests/pydantic_utils.py:60](../libs/core/tests/unit_tests/pydantic_utils_docs.md)
- **Arguments**: `obj`

#### `_schema`

- **Type**: function
- **Description**: Return the schema of the object.
- **Line**: 76
- **Reference**: [libs/core/tests/unit_tests/pydantic_utils.py:76](../libs/core/tests/unit_tests/pydantic_utils_docs.md)
- **Arguments**: `obj`

#### `remove_all_none_default`

- **Type**: function
- **Description**: Removing all none defaults.

Pydantic v1 did not generate these, but Pydantic v2 does.

The None defaults usually represent **NotRequired** fields, and the None value
is actually **incorrect** as a va
- **Line**: 31
- **Reference**: [libs/core/tests/unit_tests/pydantic_utils.py:31](../libs/core/tests/unit_tests/pydantic_utils_docs.md)
- **Arguments**: `schema`

#### `replace_all_of_with_ref`

- **Type**: function
- **Description**: Function: replace_all_of_with_ref
- **Line**: 9
- **Reference**: [libs/core/tests/unit_tests/pydantic_utils.py:9](../libs/core/tests/unit_tests/pydantic_utils_docs.md)
- **Arguments**: `schema`

### Imports

#### `langchain_core.utils.pydantic.is_basemodel_subclass`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.is_basemodel_subclass

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Null`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Object`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Recursively`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Remap`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Removing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `actually`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `any_of`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `children`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `collapse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `defined`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `definitions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `defs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `dicts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `difference`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `element`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `enumeration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `enums`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `explicitly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `fields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py

#### `generate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/pydantic_utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
