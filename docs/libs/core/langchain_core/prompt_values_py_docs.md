# Documentation: libs/core/langchain_core/prompt_values.py

## File Metadata
- **Path**: `libs/core/langchain_core/prompt_values.py`
- **Type**: .py
- **Size**: 3846 bytes (3.76 KB)
- **Lines**: 147
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""**Prompt values** for language model prompts.

Prompt values are used to represent different pieces of prompts.
They can be used to represent text, images, or chat message pieces.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import Literal, cast

from typing_extensions import TypedDict

from langchain_core.load.serializable import Serializable
from langchain_core.messages import (
    AnyMessage,
    BaseMessage,
    HumanMessage,
    get_buffer_string,
)


class PromptValue(Serializable, ABC):
    """Base abstract class for inputs to any language model.

    `PromptValues` can be converted to both LLM (pure text-generation) inputs and
    chat model inputs.
    """

    @classmethod
    def is_lc_serializable(cls) -> bool:
        """Return `True` as this class is serializable."""
        return True

    @classmethod
    def get_lc_namespace(cls) -> list[str]:
        """Get the namespace of the LangChain object.

        Returns:
            `["langchain", "schema", "prompt"]`
        """
        return ["langchain", "schema", "prompt"]

    @abstractmethod
    def to_string(self) -> str:
        """Return prompt value as string."""

    @abstractmethod
    def to_messages(self) -> list[BaseMessage]:
        """Return prompt as a list of messages."""


class StringPromptValue(PromptValue):
    """String prompt value."""

    text: str
    """Prompt text."""
    type: Literal["StringPromptValue"] = "StringPromptValue"

    @classmethod
    def get_lc_namespace(cls) -> list[str]:
        """Get the namespace of the LangChain object.

        Returns:
            `["langchain", "prompts", "base"]`
        """
        return ["langchain", "prompts", "base"]

    def to_string(self) -> str:
        """Return prompt as string."""
        return self.text

    def to_messages(self) -> list[BaseMessage]:
        """Return prompt as messages."""
        return [HumanMessage(content=self.text)]


class ChatPromptValue(PromptValue):
    """Chat prompt value.

    A type of a prompt value that is built from messages.
    """

    messages: Sequence[BaseMessage]
    """List of messages."""

    def to_string(self) -> str:
        """Return prompt as string."""
        return get_buffer_string(self.messages)

    def to_messages(self) -> list[BaseMessage]:
        """Return prompt as a list of messages."""
        return list(self.messages)

    @classmethod
    def get_lc_namespace(cls) -> list[str]:
        """Get the namespace of the LangChain object.

        Returns:
            `["langchain", "prompts", "chat"]`
        """
        return ["langchain", "prompts", "chat"]


class ImageURL(TypedDict, total=False):
    """Image URL."""

    detail: Literal["auto", "low", "high"]
    """Specifies the detail level of the image.

    Can be `'auto'`, `'low'`, or `'high'`.

    This follows OpenAI's Chat Completion API's image URL format.
    """

    url: str
    """Either a URL of the image or the base64 encoded image data."""


class ImagePromptValue(PromptValue):
    """Image prompt value."""

    image_url: ImageURL
    """Image URL."""
    type: Literal["ImagePromptValue"] = "ImagePromptValue"

    def to_string(self) -> str:
        """Return prompt (image URL) as string."""
        return self.image_url.get("url", "")

    def to_messages(self) -> list[BaseMessage]:
        """Return prompt (image URL) as messages."""
        return [HumanMessage(content=[cast("dict", self.image_url)])]


class ChatPromptValueConcrete(ChatPromptValue):
    """Chat prompt value which explicitly lists out the message types it accepts.

    For use in external schemas.
    """

    messages: Sequence[AnyMessage]
    """Sequence of messages."""

    type: Literal["ChatPromptValueConcrete"] = "ChatPromptValueConcrete"

```

---

## High-Level Overview

**Module Description:**
**Prompt values** for language model prompts.

Prompt values are used to represent different pieces of prompts.
They can be used to represent text, images, or chat message pieces.


**Summary:**
- **Imports**: 12 modules/functions imported
- **Classes**: 6 class definitions
- **Functions**: 12 function definitions

---

## Detailed Walkthrough

### Classes

#### `PromptValue` (line 24)

Base abstract class for inputs to any language model.

`PromptValues` can be converted to both LLM (pure text-generation) inputs and
chat model inputs.

**Methods**: `is_lc_serializable`, `get_lc_namespace`, `to_string`, `to_messages`

#### `StringPromptValue` (line 54)

String prompt value.

**Methods**: `get_lc_namespace`, `to_string`, `to_messages`

#### `ChatPromptValue` (line 79)

Chat prompt value.

A type of a prompt value that is built from messages.

**Methods**: `to_string`, `to_messages`, `get_lc_namespace`

#### `ImageURL` (line 106)

Image URL.

#### `ImagePromptValue` (line 121)

Image prompt value.

**Methods**: `to_string`, `to_messages`

#### `ChatPromptValueConcrete` (line 137)

Chat prompt value which explicitly lists out the message types it accepts.

For use in external schemas.

### Functions

#### `is_lc_serializable(cls)` (line 32)

Return `True` as this class is serializable.

#### `get_lc_namespace(cls)` (line 37)

Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "prompt"]`

#### `to_string(self)` (line 46)

Return prompt value as string.

#### `to_messages(self)` (line 50)

Return prompt as a list of messages.

#### `get_lc_namespace(cls)` (line 62)

Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "base"]`

#### `to_string(self)` (line 70)

Return prompt as string.

#### `to_messages(self)` (line 74)

Return prompt as messages.

#### `to_string(self)` (line 88)

Return prompt as string.

#### `to_messages(self)` (line 92)

Return prompt as a list of messages.

#### `get_lc_namespace(cls)` (line 97)

Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "chat"]`

#### `to_string(self)` (line 128)

Return prompt (image URL) as string.

#### `to_messages(self)` (line 132)

Return prompt (image URL) as messages.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `abc.ABC`
- `abc.abstractmethod`
- `collections.abc.Sequence`
- `langchain_core.load.serializable.Serializable`
- `langchain_core.messages.AnyMessage`
- `langchain_core.messages.BaseMessage`
- `langchain_core.messages.HumanMessage`
- `langchain_core.messages.get_buffer_string`
- `typing.Literal`
- `typing.cast`
- `typing_extensions.TypedDict`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/prompt_values_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
