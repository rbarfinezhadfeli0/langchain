# Keywords: libs/core/tests/unit_tests/output_parsers/test_json.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/output_parsers/test_json.py`.

---

### Classs

#### `Joke`

- **Type**: class
- **Description**: Class definition: Joke
- **Line**: 607
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:607](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Methods**: 

#### `Sample`

- **Type**: class
- **Description**: Class definition: Sample
- **Line**: 623
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:623](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Methods**: 

### Functions

#### `input_iter`

- **Type**: function
- **Description**: Function: input_iter
- **Line**: 590
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:590](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: `_`

#### `test_base_model_schema_consistency`

- **Type**: function
- **Description**: Function: test_base_model_schema_consistency
- **Line**: 606
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:606](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_parse_json`

- **Type**: function
- **Description**: Function: test_parse_json
- **Line**: 194
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:194](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: `json_string`

#### `test_parse_json_with_code_blocks`

- **Type**: function
- **Description**: Function: test_parse_json_with_code_blocks
- **Line**: 199
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:199](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_parse_json_with_code_blocks_and_newlines`

- **Type**: function
- **Description**: Function: test_parse_json_with_code_blocks_and_newlines
- **Line**: 209
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:209](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_parse_json_with_part_code_blocks`

- **Type**: function
- **Description**: Function: test_parse_json_with_part_code_blocks
- **Line**: 204
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:204](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_parse_json_with_python_dict`

- **Type**: function
- **Description**: Function: test_parse_json_with_python_dict
- **Line**: 239
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:239](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_parse_nested_json_with_escaped_quotes`

- **Type**: function
- **Description**: Function: test_parse_nested_json_with_escaped_quotes
- **Line**: 231
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:231](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: `json_string`

#### `test_parse_non_dict_json_output`

- **Type**: function
- **Description**: Function: test_parse_non_dict_json_output
- **Line**: 217
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:217](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_parse_partial_json`

- **Type**: function
- **Description**: Function: test_parse_partial_json
- **Line**: 261
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:261](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: `json_strings`

#### `test_partial_text_json_output_parser`

- **Type**: function
- **Description**: Function: test_partial_text_json_output_parser
- **Line**: 508
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:508](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_partial_text_json_output_parser_diff`

- **Type**: function
- **Description**: Function: test_partial_text_json_output_parser_diff
- **Line**: 517
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:517](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_partial_text_json_output_parser_with_json_code_block`

- **Type**: function
- **Description**: Test json parser works correctly when the response contains a json code-block.
- **Line**: 587
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:587](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_raises_error`

- **Type**: function
- **Description**: Function: test_raises_error
- **Line**: 546
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:546](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

#### `test_unicode_handling`

- **Type**: function
- **Description**: Tests if the JsonOutputParser is able to process unicodes.
- **Line**: 620
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_json.py:620](../libs/core/tests/unit_tests/output_parsers/test_json_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.output_parsers.json.SimpleJsonOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.json.SimpleJsonOutputParser

#### `langchain_core.utils.function_calling.convert_to_openai_function`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.function_calling.convert_to_openai_function

#### `langchain_core.utils.json.parse_and_check_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_and_check_json_markdown

#### `langchain_core.utils.json.parse_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_json_markdown

#### `langchain_core.utils.json.parse_partial_json`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_partial_json

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.pydantic_utils._schema`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.pydantic_utils._schema

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Bears`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Because`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `France`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Haha`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `JsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `SimpleJsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Testing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `Unicode`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `action_input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `audience`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `band`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `bear`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `bears`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `convert_to_openai_function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `country`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `country_name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_json.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
