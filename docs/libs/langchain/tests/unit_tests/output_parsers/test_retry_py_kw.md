# Keywords: libs/langchain/tests/unit_tests/output_parsers/test_retry.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/output_parsers/test_retry.py`.

---

### Classs

#### `SuccessfulParseAfterRetries`

- **Type**: class
- **Description**: Class definition: SuccessfulParseAfterRetries
- **Line**: 24
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:24](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Methods**: `parse`

### Functions

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 30
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:30](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: `self`

#### `test_retry_output_parser_output_type`

- **Type**: function
- **Description**: Function: test_retry_output_parser_output_type
- **Line**: 103
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:103](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: `base_parser`

#### `test_retry_output_parser_parse_is_not_implemented`

- **Type**: function
- **Description**: Function: test_retry_output_parser_parse_is_not_implemented
- **Line**: 112
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:112](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: 

#### `test_retry_output_parser_parse_with_prompt`

- **Type**: function
- **Description**: Function: test_retry_output_parser_parse_with_prompt
- **Line**: 37
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:37](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: 

#### `test_retry_output_parser_parse_with_prompt_fail`

- **Type**: function
- **Description**: Function: test_retry_output_parser_parse_with_prompt_fail
- **Line**: 51
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:51](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: 

#### `test_retry_output_parser_parse_with_prompt_with_retry_chain`

- **Type**: function
- **Description**: Function: test_retry_output_parser_parse_with_prompt_with_retry_chain
- **Line**: 222
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:222](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: `completion`, `prompt`, `base_parser`, `retry_chain`, `expected`

#### `test_retry_with_error_output_parser_output_type`

- **Type**: function
- **Description**: Function: test_retry_with_error_output_parser_output_type
- **Line**: 188
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:188](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: `base_parser`

#### `test_retry_with_error_output_parser_parse_is_not_implemented`

- **Type**: function
- **Description**: Function: test_retry_with_error_output_parser_parse_is_not_implemented
- **Line**: 199
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:199](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: 

#### `test_retry_with_error_output_parser_parse_with_prompt`

- **Type**: function
- **Description**: Function: test_retry_with_error_output_parser_parse_with_prompt
- **Line**: 122
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:122](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: 

#### `test_retry_with_error_output_parser_parse_with_prompt_fail`

- **Type**: function
- **Description**: Function: test_retry_with_error_output_parser_parse_with_prompt_fail
- **Line**: 136
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:136](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: 

#### `test_retry_with_error_output_parser_parse_with_prompt_with_retry_chain`

- **Type**: function
- **Description**: Function: test_retry_with_error_output_parser_parse_with_prompt_with_retry_chain
- **Line**: 279
- **Reference**: [libs/langchain/tests/unit_tests/output_parsers/test_retry.py:279](../libs/langchain/tests/unit_tests/output_parsers/test_retry_docs.md)
- **Arguments**: `completion`, `prompt`, `base_parser`, `retry_chain`, `expected`

### Imports

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `datetime.timezone`

- **Type**: import
- **Description**: Imported module or function: datetime.timezone

#### `langchain_classic.output_parsers.boolean.BooleanOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.boolean.BooleanOutputParser

#### `langchain_classic.output_parsers.datetime.DatetimeOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.datetime.DatetimeOutputParser

#### `langchain_classic.output_parsers.retry.NAIVE_RETRY_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.retry.NAIVE_RETRY_PROMPT

#### `langchain_classic.output_parsers.retry.NAIVE_RETRY_WITH_ERROR_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.retry.NAIVE_RETRY_WITH_ERROR_PROMPT

#### `langchain_classic.output_parsers.retry.RetryOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.retry.RetryOutputParser

#### `langchain_classic.output_parsers.retry.RetryWithErrorOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.retry.RetryWithErrorOutputParser

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.prompt_values.StringPromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.StringPromptValue

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnableLambda`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableLambda

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `BooleanOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `DatetimeOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `OutputType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `RetryOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `RetryWithErrorOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `StringPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `Success`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `aparse_with_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `attemp_count_before_success`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `base_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `boolean`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `completion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `datetime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `dummy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `error_msg`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `fail`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `lambda`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/output_parsers/test_retry.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
