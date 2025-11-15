# Keywords: libs/core/langchain_core/output_parsers/list.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/list.py`.

---

### Classs

#### `CommaSeparatedListOutputParser`

- **Type**: class
- **Description**: Parse the output of a model to a comma-separated list.
- **Line**: 139
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:139](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Methods**: `is_lc_serializable`, `get_lc_namespace`, `get_format_instructions`, `parse`, `_type`

#### `ListOutputParser`

- **Type**: class
- **Description**: Parse the output of a model to a list.
- **Line**: 43
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:43](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Methods**: `_type`, `parse`, `parse_iter`, `_transform`

#### `MarkdownListOutputParser`

- **Type**: class
- **Description**: Parse a Markdown list.
- **Line**: 221
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:221](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Methods**: `get_format_instructions`, `parse`, `parse_iter`, `_type`

#### `NumberedListOutputParser`

- **Type**: class
- **Description**: Parse a numbered list.
- **Line**: 188
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:188](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Methods**: `get_format_instructions`, `parse`, `parse_iter`, `_type`

### Functions

#### `_transform`

- **Type**: function
- **Description**: Function: _transform
- **Line**: 73
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:73](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `self`, `input`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 248
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:248](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `self`

#### `droplastn`

- **Type**: function
- **Description**: Drop the last n elements of an iterator.

Args:
    iter: The iterator to drop elements from.
    n: The number of elements to drop.

Yields:
    The elements of the iterator, except the last n elemen
- **Line**: 23
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:23](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `iter`, `n`

#### `get_format_instructions`

- **Type**: function
- **Description**: Return the format instructions for the Markdown list output.
- **Line**: 228
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:228](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "output_parsers", "list"]`
- **Line**: 148
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:148](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `cls`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 143
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:143](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `cls`

#### `parse`

- **Type**: function
- **Description**: Parse the output of an LLM call.

Args:
    text: The output of an LLM call.

Returns:
    A list of strings.
- **Line**: 232
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:232](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `self`, `text`

#### `parse_iter`

- **Type**: function
- **Description**: Function: parse_iter
- **Line**: 244
- **Reference**: [libs/core/langchain_core/output_parsers/list.py:244](../libs/core/langchain_core/output_parsers/list_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.deque`

- **Type**: import
- **Description**: Imported module or function: collections.deque

#### `csv`

- **Type**: import
- **Description**: Imported module or function: csv

#### `io.StringIO`

- **Type**: import
- **Description**: Imported module or function: io.StringIO

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.output_parsers.transform.BaseTransformOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.transform.BaseTransformOutputParser

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `BaseTransformOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Drop`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Keep`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `MULTILINE`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Match`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Parsers`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `StringIO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Yield`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `Your`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `_atransform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `backup`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `buffer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `chunk_content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `comma`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `complete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `continue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `delimiter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `deque`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `done_idx`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `drop`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/list.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
