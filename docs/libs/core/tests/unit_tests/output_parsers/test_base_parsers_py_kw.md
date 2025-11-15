# Keywords: libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/output_parsers/test_base_parsers.py`.

---

### Classs

#### `StrInvertCase`

- **Type**: class
- **Description**: An example parser that inverts the case of the characters in the message.
- **Line**: 56
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_base_parsers.py:56](../libs/core/tests/unit_tests/output_parsers/test_base_parsers_docs.md)
- **Methods**: `parse`, `parse_result`

### Functions

#### `parse`

- **Type**: function
- **Description**: Parse a single string into a specific format.
- **Line**: 59
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_base_parsers.py:59](../libs/core/tests/unit_tests/output_parsers/test_base_parsers_docs.md)
- **Arguments**: `self`, `text`

#### `parse_result`

- **Type**: function
- **Description**: Parse a list of model Generations into a specific format.

Args:
    result: A list of `Generation` to be parsed. The Generations are assumed
        to be different candidate outputs for a single mod
- **Line**: 64
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_base_parsers.py:64](../libs/core/tests/unit_tests/output_parsers/test_base_parsers_docs.md)
- **Arguments**: `self`, `result`

#### `test_base_generation_parser`

- **Type**: function
- **Description**: Test Base Generation Output Parser.
- **Line**: 15
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_base_parsers.py:15](../libs/core/tests/unit_tests/output_parsers/test_base_parsers_docs.md)
- **Arguments**: 

#### `test_base_transform_output_parser`

- **Type**: function
- **Description**: Test base transform output parser.
- **Line**: 53
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_base_parsers.py:53](../libs/core/tests/unit_tests/output_parsers/test_base_parsers_docs.md)
- **Arguments**: 

### Imports

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.language_models.GenericFakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.GenericFakeChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.output_parsers.BaseGenerationOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseGenerationOutputParser

#### `langchain_core.output_parsers.BaseTransformOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseTransformOutputParser

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `BaseGenerationOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `BaseTransformOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Generations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `HELLO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `HeLLO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Many`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Parser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `WORLD`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `assume`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `candidate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `coded`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `definition`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `generations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `hard`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

#### `ignored`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_base_parsers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
