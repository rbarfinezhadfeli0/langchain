# Documentation: libs/core/langchain_core/messages/block_translators/__init__.py

## File Metadata
- **Path**: `libs/core/langchain_core/messages/block_translators/__init__.py`
- **Type**: .py
- **Size**: 4249 bytes (4.15 KB)
- **Lines**: 113
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Derivations of standard content blocks from provider content.

`AIMessage` will first attempt to use a provider-specific translator if
`model_provider` is set in `response_metadata` on the message. Consequently, each
provider translator must handle all possible content response types from the provider,
including text.

If no provider is set, or if the provider does not have a registered translator,
`AIMessage` will fall back to best-effort parsing of the content into blocks using
the implementation in `BaseMessage`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable

    from langchain_core.messages import AIMessage, AIMessageChunk
    from langchain_core.messages import content as types

# Provider to translator mapping
PROVIDER_TRANSLATORS: dict[str, dict[str, Callable[..., list[types.ContentBlock]]]] = {}
"""Map model provider names to translator functions.

The dictionary maps provider names (e.g. `'openai'`, `'anthropic'`) to another
dictionary with two keys:
- `'translate_content'`: Function to translate `AIMessage` content.
- `'translate_content_chunk'`: Function to translate `AIMessageChunk` content.

When calling `content_blocks` on an `AIMessage` or `AIMessageChunk`, if
`model_provider` is set in `response_metadata`, the corresponding translator
functions will be used to parse the content into blocks. Otherwise, best-effort parsing
in `BaseMessage` will be used.
"""


def register_translator(
    provider: str,
    translate_content: Callable[[AIMessage], list[types.ContentBlock]],
    translate_content_chunk: Callable[[AIMessageChunk], list[types.ContentBlock]],
) -> None:
    """Register content translators for a provider in `PROVIDER_TRANSLATORS`.

    Args:
        provider: The model provider name (e.g. `'openai'`, `'anthropic'`).
        translate_content: Function to translate `AIMessage` content.
        translate_content_chunk: Function to translate `AIMessageChunk` content.
    """
    PROVIDER_TRANSLATORS[provider] = {
        "translate_content": translate_content,
        "translate_content_chunk": translate_content_chunk,
    }


def get_translator(
    provider: str,
) -> dict[str, Callable[..., list[types.ContentBlock]]] | None:
    """Get the translator functions for a provider.

    Args:
        provider: The model provider name.

    Returns:
        Dictionary with `'translate_content'` and `'translate_content_chunk'`
        functions, or None if no translator is registered for the provider. In such
        case, best-effort parsing in `BaseMessage` will be used.
    """
    return PROVIDER_TRANSLATORS.get(provider)


def _register_translators() -> None:
    """Register all translators in langchain-core.

    A unit test ensures all modules in `block_translators` are represented here.

    For translators implemented outside langchain-core, they can be registered by
    calling `register_translator` from within the integration package.
    """
    from langchain_core.messages.block_translators.anthropic import (  # noqa: PLC0415
        _register_anthropic_translator,
    )
    from langchain_core.messages.block_translators.bedrock import (  # noqa: PLC0415
        _register_bedrock_translator,
    )
    from langchain_core.messages.block_translators.bedrock_converse import (  # noqa: PLC0415
        _register_bedrock_converse_translator,
    )
    from langchain_core.messages.block_translators.google_genai import (  # noqa: PLC0415
        _register_google_genai_translator,
    )
    from langchain_core.messages.block_translators.google_vertexai import (  # noqa: PLC0415
        _register_google_vertexai_translator,
    )
    from langchain_core.messages.block_translators.groq import (  # noqa: PLC0415
        _register_groq_translator,
    )
    from langchain_core.messages.block_translators.openai import (  # noqa: PLC0415
        _register_openai_translator,
    )

    _register_bedrock_translator()
    _register_bedrock_converse_translator()
    _register_anthropic_translator()
    _register_google_genai_translator()
    _register_google_vertexai_translator()
    _register_groq_translator()
    _register_openai_translator()


_register_translators()

```

---

## High-Level Overview

**Module Description:**
Derivations of standard content blocks from provider content.

`AIMessage` will first attempt to use a provider-specific translator if
`model_provider` is set in `response_metadata` on the message. Consequently, each
provider translator must handle all possible content response types from the provider,
including text.

If no provider is set, or if the provider does not have a registered translator,
`AIMessage` will fall back to best-effort parsing of the content into blocks using
the implementation in `BaseMessage`.


**Summary:**
- **Imports**: 13 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Functions

#### `register_translator(provider, translate_content, translate_content_chunk)` (line 39)

Register content translators for a provider in `PROVIDER_TRANSLATORS`.

Args:
    provider: The model provider name (e.g. `'openai'`, `'anthropic'`).
    translate_content: Function to translate `AIMessage` content.
    translate_content_chunk: Function to translate `AIMessageChunk` content.

#### `get_translator(provider)` (line 57)

Get the translator functions for a provider.

Args:
    provider: The model provider name.

Returns:
    Dictionary with `'translate_content'` and `'translate_content_chunk'`
    functions, or None if no translator is registered for the provider. In such
    case, best-effort parsing in `BaseMessage` will be used.

#### `_register_translators()` (line 73)

Register all translators in langchain-core.

A unit test ensures all modules in `block_translators` are represented here.

For translators implemented outside langchain-core, they can be registered by
calling `register_translator` from within the integration package.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Callable`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.AIMessageChunk`
- `langchain_core.messages.block_translators.anthropic._register_anthropic_translator`
- `langchain_core.messages.block_translators.bedrock._register_bedrock_translator`
- `langchain_core.messages.block_translators.bedrock_converse._register_bedrock_converse_translator`
- `langchain_core.messages.block_translators.google_genai._register_google_genai_translator`
- `langchain_core.messages.block_translators.google_vertexai._register_google_vertexai_translator`
- `langchain_core.messages.block_translators.groq._register_groq_translator`
- `langchain_core.messages.block_translators.openai._register_openai_translator`
- `langchain_core.messages.content`
- `typing.TYPE_CHECKING`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/messages/block_translators/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
