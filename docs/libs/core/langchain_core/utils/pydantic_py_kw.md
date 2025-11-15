# Keywords: libs/core/langchain_core/utils/pydantic.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/utils/pydantic.py`.

---

### Classs

#### `_IgnoreUnserializable`

- **Type**: class
- **Description**: A JSON schema generator that ignores unknown types.

https://docs.pydantic.dev/latest/concepts/json_schema/#customizing-the-json-schema-generation-process
- **Line**: 189
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:189](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Methods**: `handle_invalid_for_json_schema`

### Functions

#### `_create_model_cached`

- **Type**: function
- **Description**: Function: _create_model_cached
- **Line**: 424
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:424](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: 

#### `_create_root_model`

- **Type**: function
- **Description**: Create a base class.
- **Line**: 347
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:347](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `name`, `type_`, `module_name`, `default_`

#### `_create_root_model_cached`

- **Type**: function
- **Description**: Function: _create_root_model_cached
- **Line**: 411
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:411](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `model_name`, `type_`

#### `_create_subset_model`

- **Type**: function
- **Description**: Create subset model using the same pydantic version as the input model.

Returns:
    The created subset model.
- **Line**: 273
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:273](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `name`, `model`, `field_names`

#### `_create_subset_model_v1`

- **Type**: function
- **Description**: Create a Pydantic model with only a subset of model's fields.
- **Line**: 202
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:202](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `name`, `model`, `field_names`

#### `_create_subset_model_v2`

- **Type**: function
- **Description**: Create a Pydantic model with a subset of the model fields.
- **Line**: 231
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:231](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `name`, `model`, `field_names`

#### `_remap_field_definitions`

- **Type**: function
- **Description**: This remaps fields to avoid colliding with internal pydantic fields.
- **Line**: 480
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:480](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `field_definitions`

#### `create_model`

- **Type**: function
- **Description**: Create a Pydantic model with the given field definitions.

Please use `create_model_v2` instead of this function.

Args:
    model_name: The name of the model.
    module_name: The name of the module 
- **Line**: 436
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:436](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: 

#### `create_model_v2`

- **Type**: function
- **Description**: Create a Pydantic model with the given field definitions.

Attention:
    Please do not use outside of langchain packages. This API
    is subject to change at any time.

Args:
    model_name: The nam
- **Line**: 508
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:508](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `model_name`

#### `get_fields`

- **Type**: function
- **Description**: Return the field names of a Pydantic model.

Args:
    model: The Pydantic model or instance.

Raises:
    TypeError: If the model is not a Pydantic model.
- **Line**: 319
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:319](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `model`

#### `get_pydantic_major_version`

- **Type**: function
- **Description**: DEPRECATED - Get the major version of Pydantic.

Use PYDANTIC_VERSION.major instead.

Returns:
    The major version of Pydantic.
- **Line**: 55
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:55](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: 

#### `handle_invalid_for_json_schema`

- **Type**: function
- **Description**: Function: handle_invalid_for_json_schema
- **Line**: 196
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:196](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `self`, `schema`, `error_info`

#### `is_basemodel_instance`

- **Type**: function
- **Description**: Check if the given class is an instance of Pydantic BaseModel.

Check if the given class is an instance of any of the following:

* pydantic.BaseModel in Pydantic 2.x
* pydantic.v1.BaseModel in Pydant
- **Line**: 114
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:114](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `obj`

#### `is_basemodel_subclass`

- **Type**: function
- **Description**: Check if the given class is a subclass of Pydantic BaseModel.

Check if the given class is a subclass of any of the following:

* pydantic.BaseModel in Pydantic 2.x
* pydantic.v1.BaseModel in Pydantic
- **Line**: 96
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:96](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `cls`

#### `is_pydantic_v1_subclass`

- **Type**: function
- **Description**: Check if the given class is Pydantic v1-like.

Returns:
    `True` if the given class is a subclass of Pydantic `BaseModel` 1.x.
- **Line**: 78
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:78](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `cls`

#### `is_pydantic_v2_subclass`

- **Type**: function
- **Description**: Check if the given class is Pydantic v2-like.

Returns:
    `True` if the given class is a subclass of Pydantic BaseModel 2.x.
- **Line**: 87
- **Reference**: [libs/core/langchain_core/utils/pydantic.py:87](../libs/core/langchain_core/utils/pydantic_docs.md)
- **Arguments**: `cls`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `contextlib.nullcontext`

- **Type**: import
- **Description**: Imported module or function: contextlib.nullcontext

#### `functools.lru_cache`

- **Type**: import
- **Description**: Imported module or function: functools.lru_cache

#### `functools.wraps`

- **Type**: import
- **Description**: Imported module or function: functools.wraps

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

### Identifiers

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Attention`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `BaseModelV1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Comment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Complains`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `CoreSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `DEPRECATED`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `FieldInfo`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `FieldInfoV2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `GenerateJsonSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `GenericAlias`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Handles`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `However`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Ideally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Insert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `JsonSchemaMode`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `JsonSchemaValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `ModelField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Private`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `PydanticBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `PydanticDeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Remapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Reserved`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `RootModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py

#### `TBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/pydantic.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
