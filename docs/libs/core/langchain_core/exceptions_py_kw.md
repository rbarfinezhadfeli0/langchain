# Keywords: libs/core/langchain_core/exceptions.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/exceptions.py`.

---

### Classs

#### `ErrorCode`

- **Type**: class
- **Description**: Error codes.
- **Line**: 67
- **Reference**: [libs/core/langchain_core/exceptions.py:67](../libs/core/langchain_core/exceptions_docs.md)
- **Methods**: 

#### `LangChainException`

- **Type**: class
- **Description**: General LangChain exception.
- **Line**: 7
- **Reference**: [libs/core/langchain_core/exceptions.py:7](../libs/core/langchain_core/exceptions_docs.md)
- **Methods**: 

#### `OutputParserException`

- **Type**: class
- **Description**: Exception that output parsers should raise to signify a parsing error.

This exists to differentiate parsing errors from other code or execution errors
that also may arise inside the output parser.

`
- **Line**: 15
- **Reference**: [libs/core/langchain_core/exceptions.py:15](../libs/core/langchain_core/exceptions_docs.md)
- **Methods**: `__init__`

#### `TracerException`

- **Type**: class
- **Description**: Base class for exceptions in tracers module.
- **Line**: 11
- **Reference**: [libs/core/langchain_core/exceptions.py:11](../libs/core/langchain_core/exceptions_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create an `OutputParserException`.

Args:
    error: The error that's being re-raised or an error message.
    observation: String explanation of error which can be passed to a model to
        try an
- **Line**: 25
- **Reference**: [libs/core/langchain_core/exceptions.py:25](../libs/core/langchain_core/exceptions_docs.md)
- **Arguments**: `self`, `error`, `observation`, `llm_output`, `send_to_llm`

#### `create_message`

- **Type**: function
- **Description**: Create a message with a link to the LangChain troubleshooting guide.

Args:
    message: The message to display.
    error_code: The error code to display.

Returns:
    The full message with the trou
- **Line**: 79
- **Reference**: [libs/core/langchain_core/exceptions.py:79](../libs/core/langchain_core/exceptions_docs.md)
- **Arguments**: 

### Imports

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `General`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `N818`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Used`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `arise`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `being`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `catch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `codes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `correct`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `differentiate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `display`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `driving`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `error_code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/exceptions.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
