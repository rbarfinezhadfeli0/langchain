# Keywords: libs/core/langchain_core/utils/json_schema.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/utils/json_schema.py`.

---

### Functions

#### `_dereference_refs_helper`

- **Type**: function
- **Description**: Dereference JSON Schema $ref objects, handling both pure and mixed references.

This function processes JSON Schema objects containing $ref properties by resolving
the references and merging any addit
- **Line**: 67
- **Reference**: [libs/core/langchain_core/utils/json_schema.py:67](../libs/core/langchain_core/utils/json_schema_docs.md)
- **Arguments**: `obj`, `full_schema`, `processed_refs`, `skip_keys`, `shallow_refs`

#### `_process_dict_properties`

- **Type**: function
- **Description**: Process dictionary properties, recursing into nested structures.
- **Line**: 42
- **Reference**: [libs/core/langchain_core/utils/json_schema.py:42](../libs/core/langchain_core/utils/json_schema_docs.md)
- **Arguments**: `properties`, `full_schema`, `processed_refs`, `skip_keys`

#### `_retrieve_ref`

- **Type**: function
- **Description**: Function: _retrieve_ref
- **Line**: 12
- **Reference**: [libs/core/langchain_core/utils/json_schema.py:12](../libs/core/langchain_core/utils/json_schema_docs.md)
- **Arguments**: `path`, `schema`

#### `dereference_refs`

- **Type**: function
- **Description**: Resolve and inline JSON Schema $ref references in a schema object.

This function processes a JSON Schema and resolves all $ref references by replacing
them with the actual referenced content. It hand
- **Line**: 167
- **Reference**: [libs/core/langchain_core/utils/json_schema.py:167](../libs/core/langchain_core/utils/json_schema_docs.md)
- **Arguments**: `schema_obj`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `copy.deepcopy`

- **Type**: import
- **Description**: Imported module or function: copy.deepcopy

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Basic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Circular`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Clean`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Controls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Copy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Dereference`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Detect`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Handling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Mark`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Mixed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Object`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Primitive`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Pure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Recurse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Recursively`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Reference`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Regular`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Resolve`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Skip`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Title`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `Utilities`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `additional_properties`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `alongside`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json_schema.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
