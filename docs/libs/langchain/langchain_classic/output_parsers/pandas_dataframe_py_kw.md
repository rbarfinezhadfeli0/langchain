# Keywords: libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py`.

---

### Classs

#### `PandasDataFrameOutputParser`

- **Type**: class
- **Description**: Parse an output using Pandas DataFrame format.
- **Line**: 14
- **Reference**: [libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py:14](../libs/langchain/langchain_classic/output_parsers/pandas_dataframe_docs.md)
- **Methods**: `_validate_dataframe`, `parse_array`, `parse`, `get_format_instructions`

### Functions

#### `_validate_dataframe`

- **Type**: function
- **Description**: Function: _validate_dataframe
- **Line**: 22
- **Reference**: [libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py:22](../libs/langchain/langchain_classic/output_parsers/pandas_dataframe_docs.md)
- **Arguments**: `cls`, `val`

#### `get_format_instructions`

- **Type**: function
- **Description**: Function: get_format_instructions
- **Line**: 168
- **Reference**: [libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py:168](../libs/langchain/langchain_classic/output_parsers/pandas_dataframe_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 93
- **Reference**: [libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py:93](../libs/langchain/langchain_classic/output_parsers/pandas_dataframe_docs.md)
- **Arguments**: `self`, `request`

#### `parse_array`

- **Type**: function
- **Description**: Parse the array from the request parameters.

Args:
    array: The array string to parse.
    original_request_params: The original request parameters string.

Returns:
    A tuple containing the pars
- **Line**: 35
- **Reference**: [libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py:35](../libs/langchain/langchain_classic/output_parsers/pandas_dataframe_docs.md)
- **Arguments**: `self`, `array`, `original_request_params`

### Imports

#### `langchain_classic.output_parsers.format_instructions.PANDAS_DATAFRAME_FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.format_instructions.PANDAS_DATAFRAME_FORMAT_INSTRUCTIONS

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.output_parsers.base.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.base.BaseOutputParser

#### `pandas`

- **Type**: import
- **Description**: Imported module or function: pandas

#### `pydantic.field_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.field_validator

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `DataFrame`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `IndexError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `PLR2004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Pandas`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Request`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Requested`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Unable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `Wrong`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `array_exists`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `bounds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `column`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `column_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `columns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `dataframe`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `exceeds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `field_validator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `filtered_df`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `findall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py

#### `format_instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/pandas_dataframe.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
