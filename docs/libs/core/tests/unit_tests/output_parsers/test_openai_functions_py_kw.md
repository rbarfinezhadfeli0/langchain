# Keywords: libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/output_parsers/test_openai_functions.py`.

---

### Classs

#### `Cookie`

- **Type**: class
- **Description**: Test model.
- **Line**: 180
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:180](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Methods**: 

#### `Dog`

- **Type**: class
- **Description**: Test model.
- **Line**: 186
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:186](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Methods**: 

#### `Model`

- **Type**: class
- **Description**: Test model.
- **Line**: 155
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:155](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Methods**: 

### Functions

#### `test_exceptions_raised_while_parsing`

- **Type**: function
- **Description**: Test exceptions raised correctly while using JSON parser.
- **Line**: 134
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:134](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Arguments**: `bad_message`

#### `test_json_output_function_parser`

- **Type**: function
- **Description**: Test the JSON output function parser is configured with robust defaults.
- **Line**: 16
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:16](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Arguments**: 

#### `test_json_output_function_parser_strictness`

- **Type**: function
- **Description**: Test parsing with JSON strictness on and off.
- **Line**: 88
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:88](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Arguments**: `config`

#### `test_pydantic_output_functions_parser`

- **Type**: function
- **Description**: Test pydantic output functions parser.
- **Line**: 142
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:142](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Arguments**: 

#### `test_pydantic_output_functions_parser_multiple_schemas`

- **Type**: function
- **Description**: Test that the parser works if providing multiple pydantic schemas.
- **Line**: 167
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_functions.py:167](../libs/core/tests/unit_tests/output_parsers/test_openai_functions_docs.md)
- **Arguments**: 

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.output_parsers.openai_functions.JsonOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.JsonOutputFunctionsParser

#### `langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `JsonOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `PydanticOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `arg1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `args_only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `bad_message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `chat_generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `configured`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `cookie`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `dumps`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `function_call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `function_name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `functions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `information`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `mark`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py

#### `message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_functions.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
