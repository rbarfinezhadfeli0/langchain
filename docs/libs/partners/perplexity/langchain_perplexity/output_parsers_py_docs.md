# Documentation: libs/partners/perplexity/langchain_perplexity/output_parsers.py

## File Metadata
- **Path**: `libs/partners/perplexity/langchain_perplexity/output_parsers.py`
- **Type**: .py
- **Size**: 3223 bytes (3.15 KB)
- **Lines**: 89
- **Last Modified**: 1763196665.0

---

## Original Source

```py
import re
from typing import Any, Generic

from langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser
from langchain_core.outputs import Generation
from langchain_core.utils.pydantic import TBaseModel


def strip_think_tags(text: str) -> str:
    """Removes all <think>...</think> tags and their content from text.

    This function removes all occurrences of think tags, preserving text
    before, between, and after the tags. It also handles markdown code fences.

    Args:
        text: The input text that may contain think tags.

    Returns:
        The text with all `<think>...</think>` blocks removed.
    """
    # Remove all <think>...</think> blocks using regex
    # The pattern matches <think> followed by any content (non-greedy) until </think>
    result = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)

    # Remove markdown code fence markers if present
    result = result.strip()
    if result.startswith("```json"):
        result = result[len("```json") :].strip()
    elif result.startswith("```"):
        result = result[3:].strip()

    if result.endswith("```"):
        result = result[:-3].strip()

    return result


class ReasoningJsonOutputParser(JsonOutputParser):
    """A JSON output parser that strips reasoning tags before parsing.

    This parser removes any content enclosed in <think> tags from the input text
    before delegating to the parent JsonOutputParser for JSON parsing.

    """

    def parse_result(self, result: list[Generation], *, partial: bool = False) -> Any:
        """Parse the result of an LLM call to a JSON object.

        Args:
            result: The result of the LLM call.
            partial: Whether to parse partial JSON objects.
                If `True`, the output will be a JSON object containing
                all the keys that have been returned so far.
                If `False`, the output will be the full JSON object.

        Returns:
            The parsed JSON object.

        Raises:
            OutputParserException: If the output is not valid JSON.
        """
        text = result[0].text
        text = strip_think_tags(text)
        return super().parse_result([Generation(text=text)], partial=partial)


class ReasoningStructuredOutputParser(
    PydanticOutputParser[TBaseModel], Generic[TBaseModel]
):
    """A structured output parser that strips reasoning tags before parsing.

    This parser removes any content enclosed in <think> tags from the input text
    before delegating to the parent PydanticOutputParser for structured parsing.
    """

    def parse_result(self, result: list[Generation], *, partial: bool = False) -> Any:
        """Parse the result of an LLM call to a Pydantic object.

        Args:
            result: The result of the LLM call.
            partial: Whether to parse partial JSON objects.
                If `True`, the output will be a JSON object containing
                all the keys that have been returned so far.
                If `False`, the output will be the full JSON object.
        """
        text = result[0].text
        text = strip_think_tags(text)
        return super().parse_result([Generation(text=text)], partial=partial)

```

---

## High-Level Overview

**Module Description:**
Removes all <think>...</think> tags and their content from text.

    This function removes all occurrences of think tags, preserving text
    before, between, and after the tags. It also handles markdown code fences.

    Args:
        text: The input text that may contain think tags.

    Returns:
        The text with all `<think>...</think>` blocks removed.
    

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Classes

#### `ReasoningJsonOutputParser` (line 38)

A JSON output parser that strips reasoning tags before parsing.

This parser removes any content enclosed in <think> tags from the input text
before delegating to the parent JsonOutputParser for JSON parsing.

**Methods**: `parse_result`

#### `ReasoningStructuredOutputParser` (line 67)

A structured output parser that strips reasoning tags before parsing.

This parser removes any content enclosed in <think> tags from the input text
before delegating to the parent PydanticOutputParser for structured parsing.

**Methods**: `parse_result`

### Functions

#### `strip_think_tags(text)` (line 9)

Removes all <think>...</think> tags and their content from text.

This function removes all occurrences of think tags, preserving text
before, between, and after the tags. It also handles markdown code fences.

Args:
    text: The input text that may contain think tags.

Returns:
    The text with all `<think>...</think>` blocks removed.

#### `parse_result(self, result)` (line 46)

Parse the result of an LLM call to a JSON object.

Args:
    result: The result of the LLM call.
    partial: Whether to parse partial JSON objects.
        If `True`, the output will be a JSON object containing
        all the keys that have been returned so far.
        If `False`, the output will be the full JSON object.

Returns:
    The parsed JSON object.

Raises:
    OutputParserException: If the output is not valid JSON.

#### `parse_result(self, result)` (line 76)

Parse the result of an LLM call to a Pydantic object.

Args:
    result: The result of the LLM call.
    partial: Whether to parse partial JSON objects.
        If `True`, the output will be a JSON object containing
        all the keys that have been returned so far.
        If `False`, the output will be the full JSON object.

### Dependencies

**Imported modules:**
- `langchain_core.output_parsers.JsonOutputParser`
- `langchain_core.output_parsers.PydanticOutputParser`
- `langchain_core.outputs.Generation`
- `langchain_core.utils.pydantic.TBaseModel`
- `re`
- `typing.Any`
- `typing.Generic`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/perplexity/langchain_perplexity/output_parsers_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
