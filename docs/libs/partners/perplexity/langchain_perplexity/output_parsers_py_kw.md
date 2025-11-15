# Keywords: libs/partners/perplexity/langchain_perplexity/output_parsers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/perplexity/langchain_perplexity/output_parsers.py`.

---

### Classs

#### `ReasoningJsonOutputParser`

- **Type**: class
- **Description**: A JSON output parser that strips reasoning tags before parsing.

This parser removes any content enclosed in <think> tags from the input text
before delegating to the parent JsonOutputParser for JSON 
- **Line**: 38
- **Reference**: [libs/partners/perplexity/langchain_perplexity/output_parsers.py:38](../libs/partners/perplexity/langchain_perplexity/output_parsers_docs.md)
- **Methods**: `parse_result`

#### `ReasoningStructuredOutputParser`

- **Type**: class
- **Description**: A structured output parser that strips reasoning tags before parsing.

This parser removes any content enclosed in <think> tags from the input text
before delegating to the parent PydanticOutputParser
- **Line**: 67
- **Reference**: [libs/partners/perplexity/langchain_perplexity/output_parsers.py:67](../libs/partners/perplexity/langchain_perplexity/output_parsers_docs.md)
- **Methods**: `parse_result`

### Functions

#### `parse_result`

- **Type**: function
- **Description**: Parse the result of an LLM call to a Pydantic object.

Args:
    result: The result of the LLM call.
    partial: Whether to parse partial JSON objects.
        If `True`, the output will be a JSON ob
- **Line**: 76
- **Reference**: [libs/partners/perplexity/langchain_perplexity/output_parsers.py:76](../libs/partners/perplexity/langchain_perplexity/output_parsers_docs.md)
- **Arguments**: `self`, `result`

#### `strip_think_tags`

- **Type**: function
- **Description**: Removes all <think>...</think> tags and their content from text.

This function removes all occurrences of think tags, preserving text
before, between, and after the tags. It also handles markdown cod
- **Line**: 9
- **Reference**: [libs/partners/perplexity/langchain_perplexity/output_parsers.py:9](../libs/partners/perplexity/langchain_perplexity/output_parsers_docs.md)
- **Arguments**: `text`

### Imports

#### `langchain_core.output_parsers.JsonOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.JsonOutputParser

#### `langchain_core.output_parsers.PydanticOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.PydanticOutputParser

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.utils.pydantic.TBaseModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.TBaseModel

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Generic`

- **Type**: import
- **Description**: Imported module or function: typing.Generic

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `JsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `PydanticOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Removes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `TBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `delegating`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `enclosed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `endswith`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `fence`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `fences`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `flags`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `followed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `full`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `greedy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `handles`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `json`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py

#### `keys`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/langchain_perplexity/output_parsers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
