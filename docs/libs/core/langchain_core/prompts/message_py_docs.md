# Documentation: libs/core/langchain_core/prompts/message.py

## File Metadata
- **Path**: `libs/core/langchain_core/prompts/message.py`
- **Type**: .py
- **Size**: 2636 bytes (2.57 KB)
- **Lines**: 96
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Message prompt templates."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any

from langchain_core.load import Serializable
from langchain_core.utils.interactive_env import is_interactive_env

if TYPE_CHECKING:
    from langchain_core.messages import BaseMessage
    from langchain_core.prompts.chat import ChatPromptTemplate


class BaseMessagePromptTemplate(Serializable, ABC):
    """Base class for message prompt templates."""

    @classmethod
    def is_lc_serializable(cls) -> bool:
        """Return `True` as this class is serializable."""
        return True

    @classmethod
    def get_lc_namespace(cls) -> list[str]:
        """Get the namespace of the LangChain object.

        Returns:
            `["langchain", "prompts", "chat"]`
        """
        return ["langchain", "prompts", "chat"]

    @abstractmethod
    def format_messages(self, **kwargs: Any) -> list[BaseMessage]:
        """Format messages from kwargs. Should return a list of `BaseMessage` objects.

        Args:
            **kwargs: Keyword arguments to use for formatting.

        Returns:
            List of `BaseMessage` objects.
        """

    async def aformat_messages(self, **kwargs: Any) -> list[BaseMessage]:
        """Async format messages from kwargs.

        Args:
            **kwargs: Keyword arguments to use for formatting.

        Returns:
            List of `BaseMessage` objects.
        """
        return self.format_messages(**kwargs)

    @property
    @abstractmethod
    def input_variables(self) -> list[str]:
        """Input variables for this prompt template.

        Returns:
            List of input variables.
        """

    def pretty_repr(
        self,
        html: bool = False,  # noqa: FBT001,FBT002
    ) -> str:
        """Human-readable representation.

        Args:
            html: Whether to format as HTML.

        Returns:
            Human-readable representation.
        """
        raise NotImplementedError

    def pretty_print(self) -> None:
        """Print a human-readable representation."""
        print(self.pretty_repr(html=is_interactive_env()))  # noqa: T201

    def __add__(self, other: Any) -> ChatPromptTemplate:
        """Combine two prompt templates.

        Args:
            other: Another prompt template.

        Returns:
            Combined prompt template.
        """
        # Import locally to avoid circular import.
        from langchain_core.prompts.chat import ChatPromptTemplate  # noqa: PLC0415

        prompt = ChatPromptTemplate(messages=[self])
        return prompt + other

```

---

## High-Level Overview

**Module Description:**
Message prompt templates.

**Summary:**
- **Imports**: 10 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 7 function definitions

---

## Detailed Walkthrough

### Classes

#### `BaseMessagePromptTemplate` (line 16)

Base class for message prompt templates.

**Methods**: `is_lc_serializable`, `get_lc_namespace`, `format_messages`, `input_variables`, `pretty_repr`, `pretty_print`, `__add__`

### Functions

#### `is_lc_serializable(cls)` (line 20)

Return `True` as this class is serializable.

#### `get_lc_namespace(cls)` (line 25)

Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "chat"]`

#### `format_messages(self)` (line 34)

Format messages from kwargs. Should return a list of `BaseMessage` objects.

Args:
    **kwargs: Keyword arguments to use for formatting.

Returns:
    List of `BaseMessage` objects.

#### `input_variables(self)` (line 57)

Input variables for this prompt template.

Returns:
    List of input variables.

#### `pretty_repr(self, html)` (line 64)

Human-readable representation.

Args:
    html: Whether to format as HTML.

Returns:
    Human-readable representation.

#### `pretty_print(self)` (line 78)

Print a human-readable representation.

#### `__add__(self, other)` (line 82)

Combine two prompt templates.

Args:
    other: Another prompt template.

Returns:
    Combined prompt template.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `abc.ABC`
- `abc.abstractmethod`
- `langchain_core.load.Serializable`
- `langchain_core.messages.BaseMessage`
- `langchain_core.prompts.chat.ChatPromptTemplate`
- `langchain_core.utils.interactive_env.is_interactive_env`
- `typing.Any`
- `typing.TYPE_CHECKING`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/prompts/message_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
