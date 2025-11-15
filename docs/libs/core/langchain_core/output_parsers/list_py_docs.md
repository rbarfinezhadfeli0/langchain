# Documentation: libs/core/langchain_core/output_parsers/list.py

## File Metadata
- **Path**: `libs/core/langchain_core/output_parsers/list.py`
- **Type**: .py
- **Size**: 7253 bytes (7.08 KB)
- **Lines**: 250
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Parsers for list output."""

from __future__ import annotations

import csv
import re
from abc import abstractmethod
from collections import deque
from io import StringIO
from typing import TYPE_CHECKING, TypeVar

from typing_extensions import override

from langchain_core.messages import BaseMessage
from langchain_core.output_parsers.transform import BaseTransformOutputParser

if TYPE_CHECKING:
    from collections.abc import AsyncIterator, Iterator

T = TypeVar("T")


def droplastn(
    iter: Iterator[T],  # noqa: A002
    n: int,
) -> Iterator[T]:
    """Drop the last n elements of an iterator.

    Args:
        iter: The iterator to drop elements from.
        n: The number of elements to drop.

    Yields:
        The elements of the iterator, except the last n elements.
    """
    buffer: deque[T] = deque()
    for item in iter:
        buffer.append(item)
        if len(buffer) > n:
            yield buffer.popleft()


class ListOutputParser(BaseTransformOutputParser[list[str]]):
    """Parse the output of a model to a list."""

    @property
    def _type(self) -> str:
        return "list"

    @abstractmethod
    def parse(self, text: str) -> list[str]:
        """Parse the output of an LLM call.

        Args:
            text: The output of an LLM call.

        Returns:
            A list of strings.
        """

    def parse_iter(self, text: str) -> Iterator[re.Match]:
        """Parse the output of an LLM call.

        Args:
            text: The output of an LLM call.

        Yields:
            A match object for each part of the output.
        """
        raise NotImplementedError

    @override
    def _transform(self, input: Iterator[str | BaseMessage]) -> Iterator[list[str]]:
        buffer = ""
        for chunk in input:
            if isinstance(chunk, BaseMessage):
                # Extract text
                chunk_content = chunk.content
                if not isinstance(chunk_content, str):
                    continue
                buffer += chunk_content
            else:
                # Add current chunk to buffer
                buffer += chunk
            # Parse buffer into a list of parts
            try:
                done_idx = 0
                # Yield only complete parts
                for m in droplastn(self.parse_iter(buffer), 1):
                    done_idx = m.end()
                    yield [m.group(1)]
                buffer = buffer[done_idx:]
            except NotImplementedError:
                parts = self.parse(buffer)
                # Yield only complete parts
                if len(parts) > 1:
                    for part in parts[:-1]:
                        yield [part]
                    buffer = parts[-1]
        # Yield the last part
        for part in self.parse(buffer):
            yield [part]

    @override
    async def _atransform(
        self, input: AsyncIterator[str | BaseMessage]
    ) -> AsyncIterator[list[str]]:
        buffer = ""
        async for chunk in input:
            if isinstance(chunk, BaseMessage):
                # Extract text
                chunk_content = chunk.content
                if not isinstance(chunk_content, str):
                    continue
                buffer += chunk_content
            else:
                # Add current chunk to buffer
                buffer += chunk
            # Parse buffer into a list of parts
            try:
                done_idx = 0
                # Yield only complete parts
                for m in droplastn(self.parse_iter(buffer), 1):
                    done_idx = m.end()
                    yield [m.group(1)]
                buffer = buffer[done_idx:]
            except NotImplementedError:
                parts = self.parse(buffer)
                # Yield only complete parts
                if len(parts) > 1:
                    for part in parts[:-1]:
                        yield [part]
                    buffer = parts[-1]
        # Yield the last part
        for part in self.parse(buffer):
            yield [part]


class CommaSeparatedListOutputParser(ListOutputParser):
    """Parse the output of a model to a comma-separated list."""

    @classmethod
    def is_lc_serializable(cls) -> bool:
        """Return `True` as this class is serializable."""
        return True

    @classmethod
    def get_lc_namespace(cls) -> list[str]:
        """Get the namespace of the LangChain object.

        Returns:
            `["langchain", "output_parsers", "list"]`
        """
        return ["langchain", "output_parsers", "list"]

    @override
    def get_format_instructions(self) -> str:
        """Return the format instructions for the comma-separated list output."""
        return (
            "Your response should be a list of comma separated values, "
            "eg: `foo, bar, baz` or `foo,bar,baz`"
        )

    @override
    def parse(self, text: str) -> list[str]:
        """Parse the output of an LLM call.

        Args:
            text: The output of an LLM call.

        Returns:
            A list of strings.
        """
        try:
            reader = csv.reader(
                StringIO(text), quotechar='"', delimiter=",", skipinitialspace=True
            )
            return [item for sublist in reader for item in sublist]
        except csv.Error:
            # Keep old logic for backup
            return [part.strip() for part in text.split(",")]

    @property
    def _type(self) -> str:
        return "comma-separated-list"


class NumberedListOutputParser(ListOutputParser):
    """Parse a numbered list."""

    pattern: str = r"\d+\.\s([^\n]+)"
    """The pattern to match a numbered list item."""

    @override
    def get_format_instructions(self) -> str:
        return (
            "Your response should be a numbered list with each item on a new line. "
            "For example: \n\n1. foo\n\n2. bar\n\n3. baz"
        )

    def parse(self, text: str) -> list[str]:
        """Parse the output of an LLM call.

        Args:
            text: The output of an LLM call.

        Returns:
            A list of strings.
        """
        return re.findall(self.pattern, text)

    @override
    def parse_iter(self, text: str) -> Iterator[re.Match]:
        return re.finditer(self.pattern, text)

    @property
    def _type(self) -> str:
        return "numbered-list"


class MarkdownListOutputParser(ListOutputParser):
    """Parse a Markdown list."""

    pattern: str = r"^\s*[-*]\s([^\n]+)$"
    """The pattern to match a Markdown list item."""

    @override
    def get_format_instructions(self) -> str:
        """Return the format instructions for the Markdown list output."""
        return "Your response should be a markdown list, eg: `- foo\n- bar\n- baz`"

    def parse(self, text: str) -> list[str]:
        """Parse the output of an LLM call.

        Args:
            text: The output of an LLM call.

        Returns:
            A list of strings.
        """
        return re.findall(self.pattern, text, re.MULTILINE)

    @override
    def parse_iter(self, text: str) -> Iterator[re.Match]:
        return re.finditer(self.pattern, text, re.MULTILINE)

    @property
    def _type(self) -> str:
        return "markdown-list"

```

---

## High-Level Overview

**Module Description:**
Parsers for list output.

**Summary:**
- **Imports**: 13 modules/functions imported
- **Classes**: 4 class definitions
- **Functions**: 18 function definitions

---

## Detailed Walkthrough

### Classes

#### `ListOutputParser` (line 43)

Parse the output of a model to a list.

**Methods**: `_type`, `parse`, `parse_iter`, `_transform`

#### `CommaSeparatedListOutputParser` (line 139)

Parse the output of a model to a comma-separated list.

**Methods**: `is_lc_serializable`, `get_lc_namespace`, `get_format_instructions`, `parse`, `_type`

#### `NumberedListOutputParser` (line 188)

Parse a numbered list.

**Methods**: `get_format_instructions`, `parse`, `parse_iter`, `_type`

#### `MarkdownListOutputParser` (line 221)

Parse a Markdown list.

**Methods**: `get_format_instructions`, `parse`, `parse_iter`, `_type`

### Functions

#### `droplastn(iter, n)` (line 23)

Drop the last n elements of an iterator.

Args:
    iter: The iterator to drop elements from.
    n: The number of elements to drop.

Yields:
    The elements of the iterator, except the last n elements.

#### `_type(self)` (line 47)

#### `parse(self, text)` (line 51)

Parse the output of an LLM call.

Args:
    text: The output of an LLM call.

Returns:
    A list of strings.

#### `parse_iter(self, text)` (line 61)

Parse the output of an LLM call.

Args:
    text: The output of an LLM call.

Yields:
    A match object for each part of the output.

#### `_transform(self, input)` (line 73)

#### `is_lc_serializable(cls)` (line 143)

Return `True` as this class is serializable.

#### `get_lc_namespace(cls)` (line 148)

Get the namespace of the LangChain object.

Returns:
    `["langchain", "output_parsers", "list"]`

#### `get_format_instructions(self)` (line 157)

Return the format instructions for the comma-separated list output.

#### `parse(self, text)` (line 165)

Parse the output of an LLM call.

Args:
    text: The output of an LLM call.

Returns:
    A list of strings.

#### `_type(self)` (line 184)

#### `get_format_instructions(self)` (line 195)

#### `parse(self, text)` (line 201)

Parse the output of an LLM call.

Args:
    text: The output of an LLM call.

Returns:
    A list of strings.

#### `parse_iter(self, text)` (line 213)

#### `_type(self)` (line 217)

#### `get_format_instructions(self)` (line 228)

Return the format instructions for the Markdown list output.

#### `parse(self, text)` (line 232)

Parse the output of an LLM call.

Args:
    text: The output of an LLM call.

Returns:
    A list of strings.

#### `parse_iter(self, text)` (line 244)

#### `_type(self)` (line 248)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `abc.abstractmethod`
- `collections.abc.AsyncIterator`
- `collections.abc.Iterator`
- `collections.deque`
- `csv`
- `io.StringIO`
- `langchain_core.messages.BaseMessage`
- `langchain_core.output_parsers.transform.BaseTransformOutputParser`
- `re`
- `typing.TYPE_CHECKING`
- `typing.TypeVar`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/output_parsers/list_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
