# Keywords: libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/perplexity/tests/unit_tests/test_output_parsers.py`.

---

### Classs

#### `MockCompany`

- **Type**: class
- **Description**: Mock nested Pydantic model for testing.
- **Line**: 183
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:183](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Methods**: 

#### `MockPerson`

- **Type**: class
- **Description**: Mock Pydantic model for testing.
- **Line**: 175
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:175](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Methods**: 

#### `TestReasoningJsonOutputParser`

- **Type**: class
- **Description**: Tests for ReasoningJsonOutputParser.
- **Line**: 82
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:82](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Methods**: `test_parse_json_without_think_tags`, `test_parse_json_with_think_tags`, `test_parse_json_with_multiple_think_tags`, `test_parse_markdown_json_with_think_tags`, `test_parse_complex_json_with_think_tags`, `test_parse_invalid_json_with_think_tags`, `test_parse_empty_string_after_stripping`, `test_parse_json_array_with_think_tags`, `test_partial_json_parsing_with_think_tags`

#### `TestReasoningStructuredOutputParser`

- **Type**: class
- **Description**: Tests for ReasoningStructuredOutputParser.
- **Line**: 191
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:191](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Methods**: `test_parse_structured_output_without_think_tags`, `test_parse_structured_output_with_think_tags`, `test_parse_structured_output_with_multiple_think_tags`, `test_parse_structured_output_markdown_with_think_tags`, `test_parse_nested_structured_output_with_think_tags`, `test_parse_invalid_structured_output_with_think_tags`, `test_parse_structured_wrong_type_with_think_tags`, `test_parse_empty_after_stripping_think_tags`, `test_get_format_instructions`, `test_partial_structured_parsing_with_think_tags`

#### `TestStripThinkTags`

- **Type**: class
- **Description**: Tests for the strip_think_tags function.
- **Line**: 15
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:15](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Methods**: `test_strip_simple_think_tags`, `test_strip_multiple_think_tags`, `test_strip_nested_like_think_tags`, `test_strip_think_tags_no_closing_tag`, `test_strip_think_tags_empty_content`, `test_strip_think_tags_no_tags`, `test_strip_think_tags_only_tags`, `test_strip_think_tags_multiline`, `test_strip_think_tags_with_special_chars`

### Functions

#### `test_get_format_instructions`

- **Type**: function
- **Description**: Test that format instructions work correctly.
- **Line**: 306
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:306](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_multiline_think_tags_with_structured_output`

- **Type**: function
- **Description**: Test parsing structured output with multiline think tags.
- **Line**: 340
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:340](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_complex_json_with_think_tags`

- **Type**: function
- **Description**: Test parsing complex nested JSON with think tags.
- **Line**: 120
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:120](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_empty_after_stripping_think_tags`

- **Type**: function
- **Description**: Test handling when only think tags remain.
- **Line**: 296
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:296](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_empty_string_after_stripping`

- **Type**: function
- **Description**: Test parsing when only think tags remain.
- **Line**: 149
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:149](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_invalid_json_with_think_tags`

- **Type**: function
- **Description**: Test that invalid JSON raises an exception even with think tags.
- **Line**: 141
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:141](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_invalid_structured_output_with_think_tags`

- **Type**: function
- **Description**: Test that invalid structured output raises exception.
- **Line**: 274
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:274](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_json_array_with_think_tags`

- **Type**: function
- **Description**: Test parsing JSON array with think tags.
- **Line**: 157
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:157](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_json_with_multiple_think_tags`

- **Type**: function
- **Description**: Test parsing JSON with multiple think tags.
- **Line**: 101
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:101](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_json_with_think_tags`

- **Type**: function
- **Description**: Test parsing JSON with think tags.
- **Line**: 93
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:93](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_json_without_think_tags`

- **Type**: function
- **Description**: Test parsing JSON without think tags.
- **Line**: 85
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:85](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_markdown_json_with_think_tags`

- **Type**: function
- **Description**: Test parsing markdown-wrapped JSON with think tags.
- **Line**: 109
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:109](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_nested_structured_output_with_think_tags`

- **Type**: function
- **Description**: Test parsing nested Pydantic models with think tags.
- **Line**: 251
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:251](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_structured_output_markdown_with_think_tags`

- **Type**: function
- **Description**: Test parsing markdown-wrapped structured output with think tags.
- **Line**: 235
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:235](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_structured_output_with_multiple_think_tags`

- **Type**: function
- **Description**: Test parsing with multiple think tags.
- **Line**: 221
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:221](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_structured_output_with_think_tags`

- **Type**: function
- **Description**: Test parsing structured output with think tags.
- **Line**: 207
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:207](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_structured_output_without_think_tags`

- **Type**: function
- **Description**: Test parsing structured output without think tags.
- **Line**: 194
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:194](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parse_structured_wrong_type_with_think_tags`

- **Type**: function
- **Description**: Test that wrong types raise validation errors.
- **Line**: 285
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:285](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_parser_with_think_tags_in_json_values`

- **Type**: function
- **Description**: Test that think tags in JSON string values don't cause issues.
- **Line**: 327
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:327](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_partial_json_parsing_with_think_tags`

- **Type**: function
- **Description**: Test partial JSON parsing with think tags.
- **Line**: 165
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:165](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_partial_structured_parsing_with_think_tags`

- **Type**: function
- **Description**: Test partial parsing of structured output with think tags.
- **Line**: 315
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:315](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_multiple_think_tags`

- **Type**: function
- **Description**: Test stripping multiple think tags.
- **Line**: 24
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:24](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_nested_like_think_tags`

- **Type**: function
- **Description**: Test stripping think tags that might appear nested.
- **Line**: 31
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:31](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_simple_think_tags`

- **Type**: function
- **Description**: Test stripping simple think tags.
- **Line**: 18
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:18](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_think_tags_empty_content`

- **Type**: function
- **Description**: Test stripping empty think tags.
- **Line**: 46
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:46](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_think_tags_multiline`

- **Type**: function
- **Description**: Test stripping think tags across multiple lines.
- **Line**: 64
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:64](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_think_tags_no_closing_tag`

- **Type**: function
- **Description**: Test handling of think tags without closing tag.
- **Line**: 39
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:39](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_think_tags_no_tags`

- **Type**: function
- **Description**: Test text without any think tags.
- **Line**: 52
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:52](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_think_tags_only_tags`

- **Type**: function
- **Description**: Test text containing only think tags.
- **Line**: 58
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:58](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

#### `test_strip_think_tags_with_special_chars`

- **Type**: function
- **Description**: Test think tags containing special characters.
- **Line**: 75
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_output_parsers.py:75](../libs/partners/perplexity/tests/unit_tests/test_output_parsers_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_perplexity.output_parsers.ReasoningJsonOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_perplexity.output_parsers.ReasoningJsonOutputParser

#### `langchain_perplexity.output_parsers.ReasoningStructuredOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_perplexity.output_parsers.ReasoningStructuredOutputParser

#### `langchain_perplexity.output_parsers.strip_think_tags`

- **Type**: import
- **Description**: Imported module or function: langchain_perplexity.output_parsers.strip_think_tags

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `After`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Alice`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Brown`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Building`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Company`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Consider`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Corp`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Creating`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Jane`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `John`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Partial`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `ReasoningJsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `ReasoningStructuredOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Smith`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Starting`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Step`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Structure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Tech`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Think`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Treats`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Wilson`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `With`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `Year`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `address`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `alice`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `appear`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_output_parsers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
