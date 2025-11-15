# Keywords: libs/core/langchain_core/structured_query.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/structured_query.py`.

---

### Classs

#### `Comparator`

- **Type**: class
- **Description**: Enumerator of the comparison operators.
- **Line**: 106
- **Reference**: [libs/core/langchain_core/structured_query.py:106](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: 

#### `Comparison`

- **Type**: class
- **Description**: Comparison to a value.
- **Line**: 125
- **Reference**: [libs/core/langchain_core/structured_query.py:125](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: `__init__`

#### `Expr`

- **Type**: class
- **Description**: Base class for all expressions.
- **Line**: 81
- **Reference**: [libs/core/langchain_core/structured_query.py:81](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: `accept`

#### `FilterDirective`

- **Type**: class
- **Description**: Filtering expression.
- **Line**: 121
- **Reference**: [libs/core/langchain_core/structured_query.py:121](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: 

#### `Operation`

- **Type**: class
- **Description**: Logical operation over other directives.
- **Line**: 151
- **Reference**: [libs/core/langchain_core/structured_query.py:151](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: `__init__`

#### `Operator`

- **Type**: class
- **Description**: Enumerator of the operations.
- **Line**: 98
- **Reference**: [libs/core/langchain_core/structured_query.py:98](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: 

#### `StructuredQuery`

- **Type**: class
- **Description**: Structured query.
- **Line**: 172
- **Reference**: [libs/core/langchain_core/structured_query.py:172](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: `__init__`

#### `Visitor`

- **Type**: class
- **Description**: Defines interface for IR translation using a visitor pattern.
- **Line**: 15
- **Reference**: [libs/core/langchain_core/structured_query.py:15](../libs/core/langchain_core/structured_query_docs.md)
- **Methods**: `_validate_func`, `visit_operation`, `visit_comparison`, `visit_structured_query`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a StructuredQuery.

Args:
    query: The query string.
    filter: The filtering expression.
    limit: The limit on the number of results.
- **Line**: 182
- **Reference**: [libs/core/langchain_core/structured_query.py:182](../libs/core/langchain_core/structured_query_docs.md)
- **Arguments**: `self`, `query`, `filter`, `limit`

#### `_to_snake_case`

- **Type**: function
- **Description**: Convert a name into snake_case.
- **Line**: 70
- **Reference**: [libs/core/langchain_core/structured_query.py:70](../libs/core/langchain_core/structured_query_docs.md)
- **Arguments**: `name`

#### `_validate_func`

- **Type**: function
- **Description**: Function: _validate_func
- **Line**: 23
- **Reference**: [libs/core/langchain_core/structured_query.py:23](../libs/core/langchain_core/structured_query_docs.md)
- **Arguments**: `self`, `func`

#### `accept`

- **Type**: function
- **Description**: Accept a visitor.

Args:
    visitor: visitor to accept.

Returns:
    result of visiting.
- **Line**: 84
- **Reference**: [libs/core/langchain_core/structured_query.py:84](../libs/core/langchain_core/structured_query_docs.md)
- **Arguments**: `self`, `visitor`

#### `visit_comparison`

- **Type**: function
- **Description**: Translate a Comparison.

Args:
    comparison: Comparison to translate.
- **Line**: 54
- **Reference**: [libs/core/langchain_core/structured_query.py:54](../libs/core/langchain_core/structured_query_docs.md)
- **Arguments**: `self`, `comparison`

#### `visit_operation`

- **Type**: function
- **Description**: Translate an Operation.

Args:
    operation: Operation to translate.
- **Line**: 46
- **Reference**: [libs/core/langchain_core/structured_query.py:46](../libs/core/langchain_core/structured_query_docs.md)
- **Arguments**: `self`, `operation`

#### `visit_structured_query`

- **Type**: function
- **Description**: Translate a StructuredQuery.

Args:
    structured_query: StructuredQuery to translate.
- **Line**: 62
- **Reference**: [libs/core/langchain_core/structured_query.py:62](../libs/core/langchain_core/structured_query_docs.md)
- **Arguments**: `self`, `structured_query`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Accept`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `CONTAIN`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Defines`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Enumerator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Filtering`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Internal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `LIKE`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Limit`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Logical`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Structured`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `Translate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `allowed_comparators`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `allowed_operators`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `char`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `comparator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `comparators`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `compare`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `comparison`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `directives`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `disallowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `enumerate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `exists`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `expression`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py

#### `expressions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/structured_query.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
