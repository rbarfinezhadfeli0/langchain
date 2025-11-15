# Documentation: libs/core/langchain_core/exceptions.py

## File Metadata
- **Path**: `libs/core/langchain_core/exceptions.py`
- **Type**: .py
- **Size**: 3340 bytes (3.26 KB)
- **Lines**: 94
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Custom **exceptions** for LangChain."""

from enum import Enum
from typing import Any


class LangChainException(Exception):  # noqa: N818
    """General LangChain exception."""


class TracerException(LangChainException):
    """Base class for exceptions in tracers module."""


class OutputParserException(ValueError, LangChainException):  # noqa: N818
    """Exception that output parsers should raise to signify a parsing error.

    This exists to differentiate parsing errors from other code or execution errors
    that also may arise inside the output parser.

    `OutputParserException` will be available to catch and handle in ways to fix the
    parsing error, while other errors will be raised.
    """

    def __init__(
        self,
        error: Any,
        observation: str | None = None,
        llm_output: str | None = None,
        send_to_llm: bool = False,  # noqa: FBT001,FBT002
    ):
        """Create an `OutputParserException`.

        Args:
            error: The error that's being re-raised or an error message.
            observation: String explanation of error which can be passed to a model to
                try and remediate the issue.
            llm_output: String model output which is error-ing.

            send_to_llm: Whether to send the observation and llm_output back to an Agent
                after an `OutputParserException` has been raised.

                This gives the underlying model driving the agent the context that the
                previous output was improperly structured, in the hopes that it will
                update the output to the correct format.

        Raises:
            ValueError: If `send_to_llm` is `True` but either observation or
                `llm_output` are not provided.
        """
        if isinstance(error, str):
            error = create_message(
                message=error, error_code=ErrorCode.OUTPUT_PARSING_FAILURE
            )
        super().__init__(error)
        if send_to_llm and (observation is None or llm_output is None):
            msg = (
                "Arguments 'observation' & 'llm_output'"
                " are required if 'send_to_llm' is True"
            )
            raise ValueError(msg)
        self.observation = observation
        self.llm_output = llm_output
        self.send_to_llm = send_to_llm


class ErrorCode(Enum):
    """Error codes."""

    INVALID_PROMPT_INPUT = "INVALID_PROMPT_INPUT"
    INVALID_TOOL_RESULTS = "INVALID_TOOL_RESULTS"  # Used in JS; not Py (yet)
    MESSAGE_COERCION_FAILURE = "MESSAGE_COERCION_FAILURE"
    MODEL_AUTHENTICATION = "MODEL_AUTHENTICATION"  # Used in JS; not Py (yet)
    MODEL_NOT_FOUND = "MODEL_NOT_FOUND"  # Used in JS; not Py (yet)
    MODEL_RATE_LIMIT = "MODEL_RATE_LIMIT"  # Used in JS; not Py (yet)
    OUTPUT_PARSING_FAILURE = "OUTPUT_PARSING_FAILURE"


def create_message(*, message: str, error_code: ErrorCode) -> str:
    """Create a message with a link to the LangChain troubleshooting guide.

    Args:
        message: The message to display.
        error_code: The error code to display.

    Returns:
        The full message with the troubleshooting link.
    """
    return (
        f"{message}\n"
        "For troubleshooting, visit: https://docs.langchain.com/oss/python/langchain"
        f"/errors/{error_code.value} "
    )

```

---

## High-Level Overview

**Module Description:**
Custom **exceptions** for LangChain.

**Summary:**
- **Imports**: 2 modules/functions imported
- **Classes**: 4 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Classes

#### `LangChainException` (line 7)

General LangChain exception.

#### `TracerException` (line 11)

Base class for exceptions in tracers module.

#### `OutputParserException` (line 15)

Exception that output parsers should raise to signify a parsing error.

This exists to differentiate parsing errors from other code or execution errors
that also may arise inside the output parser.

`OutputParserException` will be available to catch and handle in ways to fix the
parsing error, while other errors will be raised.

**Methods**: `__init__`

#### `ErrorCode` (line 67)

Error codes.

### Functions

#### `create_message()` (line 79)

Create a message with a link to the LangChain troubleshooting guide.

Args:
    message: The message to display.
    error_code: The error code to display.

Returns:
    The full message with the troubleshooting link.

#### `__init__(self, error, observation, llm_output, send_to_llm)` (line 25)

Create an `OutputParserException`.

Args:
    error: The error that's being re-raised or an error message.
    observation: String explanation of error which can be passed to a model to
        try and remediate the issue.
    llm_output: String model output which is error-ing.

    send_to_llm: Whether to send the observation and llm_output back to an Agent
        after an `OutputParserException` has been raised.

        This gives the underlying model driving the agent the context that the
 

### Dependencies

**Imported modules:**
- `enum.Enum`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/exceptions_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
