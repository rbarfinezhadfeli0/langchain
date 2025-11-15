# Documentation: libs/core/tests/unit_tests/output_parsers/test_base_parsers.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/output_parsers/test_base_parsers.py`
- **Type**: .py
- **Size**: 4024 bytes (3.93 KB)
- **Lines**: 94
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Module to test base parser implementations."""

from typing_extensions import override

from langchain_core.exceptions import OutputParserException
from langchain_core.language_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langchain_core.output_parsers import (
    BaseGenerationOutputParser,
    BaseTransformOutputParser,
)
from langchain_core.outputs import ChatGeneration, Generation


def test_base_generation_parser() -> None:
    """Test Base Generation Output Parser."""

    class StrInvertCase(BaseGenerationOutputParser[str]):
        """An example parser that inverts the case of the characters in the message."""

        @override
        def parse_result(
            self, result: list[Generation], *, partial: bool = False
        ) -> str:
            """Parse a list of model Generations into a specific format.

            Args:
                result: A list of `Generation` to be parsed. The Generations are assumed
                    to be different candidate outputs for a single model input.
                    Many parsers assume that only a single generation is passed it in.
                    We will assert for that
                partial: Whether to allow partial results. This is used for parsers
                         that support streaming
            """
            if len(result) != 1:
                msg = "This output parser can only be used with a single generation."
                raise NotImplementedError(msg)
            generation = result[0]
            if not isinstance(generation, ChatGeneration):
                # Say that this one only works with chat generations
                msg = "This output parser can only be used with a chat generation."
                raise OutputParserException(msg)

            content = generation.message.content
            assert isinstance(content, str)
            return content.swapcase()

    model = GenericFakeChatModel(messages=iter([AIMessage(content="hEllo")]))
    chain = model | StrInvertCase()
    assert chain.invoke("") == "HeLLO"


def test_base_transform_output_parser() -> None:
    """Test base transform output parser."""

    class StrInvertCase(BaseTransformOutputParser[str]):
        """An example parser that inverts the case of the characters in the message."""

        def parse(self, text: str) -> str:
            """Parse a single string into a specific format."""
            raise NotImplementedError

        @override
        def parse_result(
            self, result: list[Generation], *, partial: bool = False
        ) -> str:
            """Parse a list of model Generations into a specific format.

            Args:
                result: A list of `Generation` to be parsed. The Generations are assumed
                    to be different candidate outputs for a single model input.
                    Many parsers assume that only a single generation is passed it in.
                    We will assert for that
                partial: Whether to allow partial results. This is used for parsers
                         that support streaming
            """
            if len(result) != 1:
                msg = "This output parser can only be used with a single generation."
                raise NotImplementedError(msg)
            generation = result[0]
            if not isinstance(generation, ChatGeneration):
                # Say that this one only works with chat generations
                msg = "This output parser can only be used with a chat generation."
                raise OutputParserException(msg)
            content = generation.message.content
            assert isinstance(content, str)
            return content.swapcase()

    model = GenericFakeChatModel(messages=iter([AIMessage(content="hello world")]))
    chain = model | StrInvertCase()
    # inputs to models are ignored, response is hard-coded in model definition
    chunks = list(chain.stream(""))
    assert chunks == ["HELLO", " ", "WORLD"]

```

---

## High-Level Overview

**Module Description:**
Module to test base parser implementations.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Classes

#### `StrInvertCase` (line 18)

An example parser that inverts the case of the characters in the message.

**Methods**: `parse_result`

#### `StrInvertCase` (line 56)

An example parser that inverts the case of the characters in the message.

**Methods**: `parse`, `parse_result`

### Functions

#### `test_base_generation_parser()` (line 15)

Test Base Generation Output Parser.

#### `test_base_transform_output_parser()` (line 53)

Test base transform output parser.

#### `parse_result(self, result)` (line 22)

Parse a list of model Generations into a specific format.

Args:
    result: A list of `Generation` to be parsed. The Generations are assumed
        to be different candidate outputs for a single model input.
        Many parsers assume that only a single generation is passed it in.
        We will assert for that
    partial: Whether to allow partial results. This is used for parsers
             that support streaming

#### `parse(self, text)` (line 59)

Parse a single string into a specific format.

#### `parse_result(self, result)` (line 64)

Parse a list of model Generations into a specific format.

Args:
    result: A list of `Generation` to be parsed. The Generations are assumed
        to be different candidate outputs for a single model input.
        Many parsers assume that only a single generation is passed it in.
        We will assert for that
    partial: Whether to allow partial results. This is used for parsers
             that support streaming

### Dependencies

**Imported modules:**
- `langchain_core.exceptions.OutputParserException`
- `langchain_core.language_models.GenericFakeChatModel`
- `langchain_core.messages.AIMessage`
- `langchain_core.output_parsers.BaseGenerationOutputParser`
- `langchain_core.output_parsers.BaseTransformOutputParser`
- `langchain_core.outputs.ChatGeneration`
- `langchain_core.outputs.Generation`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/core/tests/unit_tests/output_parsers/test_base_parsers.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
