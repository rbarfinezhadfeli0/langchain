# Keywords: libs/core/tests/unit_tests/utils/test_json_schema.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/utils/test_json_schema.py`.

---

### Classs

#### `Status`

- **Type**: class
- **Description**: Class definition: Status
- **Line**: 793
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:793](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Methods**: 

### Functions

#### `a_test_tool`

- **Type**: function
- **Description**: Function: a_test_tool
- **Line**: 799
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:799](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: `status`

#### `test_convert_to_openai_tool_preserves_enum_defaults`

- **Type**: function
- **Description**: Test that we preserve default values from enum parameters.
- **Line**: 790
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:790](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_array_with_mixed_refs`

- **Type**: function
- **Description**: Test arrays containing mixed $ref objects.
- **Line**: 654
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:654](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_complex_pattern`

- **Type**: function
- **Description**: Test pattern that caused infinite recursion in MCP server schemas.
- **Line**: 487
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:487](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_cyclical_mixed_refs`

- **Type**: function
- **Description**: Test cyclical references with mixed $ref properties don't cause loops.
- **Line**: 559
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:559](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_cyclical_refs`

- **Type**: function
- **Description**: Function: test_dereference_refs_cyclical_refs
- **Line**: 224
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:224](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_empty_mixed_ref`

- **Type**: function
- **Description**: Test mixed $ref with empty other properties.
- **Line**: 604
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:604](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_integer_ref`

- **Type**: function
- **Description**: Function: test_dereference_refs_integer_ref
- **Line**: 160
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:160](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_list_index`

- **Type**: function
- **Description**: Test dereferencing refs that use list indices (e.g., anyOf/1).
- **Line**: 275
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:275](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_missing_ref`

- **Type**: function
- **Description**: Function: test_dereference_refs_missing_ref
- **Line**: 137
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:137](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_mixed_ref_cyclical_with_properties`

- **Type**: function
- **Description**: Test cyclical mixed $refs preserve non-ref properties correctly.
- **Line**: 716
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:716](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_mixed_ref_overrides_property`

- **Type**: function
- **Description**: Test that mixed $ref properties override resolved properties correctly.
- **Line**: 686
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:686](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

#### `test_dereference_refs_mixed_ref_with_properties`

- **Type**: function
- **Description**: Test dereferencing refs that have $ref plus other properties.
- **Line**: 455
- **Reference**: [libs/core/tests/unit_tests/utils/test_json_schema.py:455](../libs/core/tests/unit_tests/utils/test_json_schema_docs.md)
- **Arguments**: 

### Imports

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langchain_core.utils.function_calling.convert_to_openai_tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.function_calling.convert_to_openai_tool

#### `langchain_core.utils.json_schema.dereference_refs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json_schema.dereference_refs

#### `packaging.version.Version`

- **Type**: import
- **Description**: Imported module or function: packaging.version.Version

#### `pydantic`

- **Type**: import
- **Description**: Imported module or function: pydantic

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `BaseType`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `COMPLETED`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Cycle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `ERROR`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Index`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Item`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Just`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Mixed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Negative`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Node`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Older`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Original`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Overridden`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `PENDING`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Recursion`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Reference`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Request`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `SimpleString`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Title`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `UserProfile`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `Version`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `With`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `__version__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `actual_allof`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `actual_dict_key`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `actual_oneof`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `arrays`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `bounds`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `broken`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py

#### `cause`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/utils/test_json_schema.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
