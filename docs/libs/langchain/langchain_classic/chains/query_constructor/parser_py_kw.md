# Keywords: libs/langchain/langchain_classic/chains/query_constructor/parser.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/query_constructor/parser.py`.

---

### Classs

#### `ISO8601Date`

- **Type**: class
- **Description**: A date in ISO 8601 format (YYYY-MM-DD).
- **Line**: 63
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:63](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Methods**: 

#### `ISO8601DateTime`

- **Type**: class
- **Description**: A datetime in ISO 8601 format (YYYY-MM-DDTHH:MM:SS).
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:70](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Methods**: 

#### `QueryTransformer`

- **Type**: class
- **Description**: Transform a query string into an intermediate representation.
- **Line**: 78
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:78](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Methods**: `__init__`, `program`, `func_call`, `_match_func_name`, `args`, `false`, `true`, `list`, `int`, `float`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the QueryTransformer.

Args:
    *args: Positional arguments.
    allowed_comparators: Optional sequence of allowed comparators.
    allowed_operators: Optional sequence of allowed operator
- **Line**: 81
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:81](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`

#### `_match_func_name`

- **Type**: function
- **Description**: Function: _match_func_name
- **Line**: 134
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:134](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `func_name`

#### `args`

- **Type**: function
- **Description**: Transforms items into a tuple.

Args:
    items: The items to transform.
- **Line**: 163
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:163](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`

#### `date`

- **Type**: function
- **Description**: Transforms an item into a ISO8601Date object.

Args:
    item: The item to transform.

Raises:
    ValueError: If the item is not in ISO 8601 date format.
- **Line**: 205
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:205](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `item`

#### `datetime`

- **Type**: function
- **Description**: Transforms an item into a ISO8601DateTime object.

Args:
    item: The item to transform.

Raises:
    ValueError: If the item is not in ISO 8601 datetime format.
- **Line**: 225
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:225](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `item`

#### `false`

- **Type**: function
- **Description**: Returns false.
- **Line**: 171
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:171](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`

#### `float`

- **Type**: function
- **Description**: Transforms an item into a float.

Args:
    item: The item to transform.
- **Line**: 197
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:197](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `item`

#### `func_call`

- **Type**: function
- **Description**: Transform a function name and args into a FilterDirective.

Args:
    func_name: The name of the function.
    args: The arguments passed to the function.

Returns:
    The filter directive.

Raises:

- **Line**: 107
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:107](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `func_name`, `args`

#### `get_parser`

- **Type**: function
- **Description**: Return a parser for the query language.

Args:
    allowed_comparators: The allowed comparators.
    allowed_operators: The allowed operators.
    allowed_attributes: The allowed attributes.

Returns:
- **Line**: 257
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:257](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `allowed_comparators`, `allowed_operators`, `allowed_attributes`

#### `int`

- **Type**: function
- **Description**: Transforms an item into an int.

Args:
    item: The item to transform.
- **Line**: 189
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:189](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `item`

#### `list`

- **Type**: function
- **Description**: Transforms an item into a list.

Args:
    item: The item to transform.
- **Line**: 179
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:179](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `item`

#### `program`

- **Type**: function
- **Description**: Transform the items into a tuple.
- **Line**: 103
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:103](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`

#### `string`

- **Type**: function
- **Description**: Transforms an item into a string.

Removes escaped quotes.

Args:
    item: The item to transform.
- **Line**: 246
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:246](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`, `item`

#### `true`

- **Type**: function
- **Description**: Returns true.
- **Line**: 175
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:175](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: `self`

#### `v_args`

- **Type**: function
- **Description**: Dummy decorator for when lark is not installed.
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/parser.py:16](../libs/langchain/langchain_classic/chains/query_constructor/parser_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.structured_query.Comparator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Comparator

#### `langchain_core.structured_query.Comparison`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Comparison

#### `langchain_core.structured_query.FilterDirective`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.FilterDirective

#### `langchain_core.structured_query.Operation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Operation

#### `langchain_core.structured_query.Operator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Operator

#### `langchain_core.utils.check_package_version`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.check_package_version

#### `lark.Lark`

- **Type**: import
- **Description**: Imported module or function: lark.Lark

#### `lark.Transformer`

- **Type**: import
- **Description**: Imported module or function: lark.Transformer

#### `lark.v_args`

- **Type**: import
- **Description**: Imported module or function: lark.v_args

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing_extensions.TypedDict`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.TypedDict

#### `warnings`

- **Type**: import
- **Description**: Imported module or function: warnings

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `CNAME`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Comparator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Comparison`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `DATE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `DATETIME`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `DDTHH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `DTZ007`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Dates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Datetime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Dummy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `FALSE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `FilterDirective`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `GRAMMAR`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Lark`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Operation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Operator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Positional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Removes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `TRUE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Transform`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Transformer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Transforms`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `Valid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `YYYY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `allowed_attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `allowed_comparators`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `allowed_operators`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/parser.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
