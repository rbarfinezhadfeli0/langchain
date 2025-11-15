# Documentation: libs/langchain/langchain_classic/callbacks/streaming_aiter_final_only.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/callbacks/streaming_aiter_final_only.py`
- **Type**: .py
- **Size**: 3542 bytes (3.46 KB)
- **Lines**: 99
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

from typing import Any

from langchain_core.outputs import LLMResult
from typing_extensions import override

from langchain_classic.callbacks.streaming_aiter import AsyncIteratorCallbackHandler

DEFAULT_ANSWER_PREFIX_TOKENS = ["Final", "Answer", ":"]


class AsyncFinalIteratorCallbackHandler(AsyncIteratorCallbackHandler):
    """Callback handler that returns an async iterator.

    Only the final output of the agent will be iterated.
    """

    def append_to_last_tokens(self, token: str) -> None:
        """Append token to the last tokens."""
        self.last_tokens.append(token)
        self.last_tokens_stripped.append(token.strip())
        if len(self.last_tokens) > len(self.answer_prefix_tokens):
            self.last_tokens.pop(0)
            self.last_tokens_stripped.pop(0)

    def check_if_answer_reached(self) -> bool:
        """Check if the answer has been reached."""
        if self.strip_tokens:
            return self.last_tokens_stripped == self.answer_prefix_tokens_stripped
        return self.last_tokens == self.answer_prefix_tokens

    def __init__(
        self,
        *,
        answer_prefix_tokens: list[str] | None = None,
        strip_tokens: bool = True,
        stream_prefix: bool = False,
    ) -> None:
        """Instantiate AsyncFinalIteratorCallbackHandler.

        Args:
            answer_prefix_tokens: Token sequence that prefixes the answer.
                Default is ["Final", "Answer", ":"]
            strip_tokens: Ignore white spaces and new lines when comparing
                answer_prefix_tokens to last tokens? (to determine if answer has been
                reached)
            stream_prefix: Should answer prefix itself also be streamed?
        """
        super().__init__()
        if answer_prefix_tokens is None:
            self.answer_prefix_tokens = DEFAULT_ANSWER_PREFIX_TOKENS
        else:
            self.answer_prefix_tokens = answer_prefix_tokens
        if strip_tokens:
            self.answer_prefix_tokens_stripped = [
                token.strip() for token in self.answer_prefix_tokens
            ]
        else:
            self.answer_prefix_tokens_stripped = self.answer_prefix_tokens
        self.last_tokens = [""] * len(self.answer_prefix_tokens)
        self.last_tokens_stripped = [""] * len(self.answer_prefix_tokens)
        self.strip_tokens = strip_tokens
        self.stream_prefix = stream_prefix
        self.answer_reached = False

    @override
    async def on_llm_start(
        self,
        serialized: dict[str, Any],
        prompts: list[str],
        **kwargs: Any,
    ) -> None:
        # If two calls are made in a row, this resets the state
        self.done.clear()
        self.answer_reached = False

    @override
    async def on_llm_end(self, response: LLMResult, **kwargs: Any) -> None:
        if self.answer_reached:
            self.done.set()

    @override
    async def on_llm_new_token(self, token: str, **kwargs: Any) -> None:
        # Remember the last n tokens, where n = len(answer_prefix_tokens)
        self.append_to_last_tokens(token)

        # Check if the last n tokens match the answer_prefix_tokens list ...
        if self.check_if_answer_reached():
            self.answer_reached = True
            if self.stream_prefix:
                for t in self.last_tokens:
                    self.queue.put_nowait(t)
            return

        # If yes, then put tokens from now on
        if self.answer_reached:
            self.queue.put_nowait(token)

```

---

## High-Level Overview

**Module Description:**
Callback handler that returns an async iterator.

    Only the final output of the agent will be iterated.
    

**Summary:**
- **Imports**: 5 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Classes

#### `AsyncFinalIteratorCallbackHandler` (line 13)

Callback handler that returns an async iterator.

Only the final output of the agent will be iterated.

**Methods**: `append_to_last_tokens`, `check_if_answer_reached`, `__init__`

### Functions

#### `append_to_last_tokens(self, token)` (line 19)

Append token to the last tokens.

#### `check_if_answer_reached(self)` (line 27)

Check if the answer has been reached.

#### `__init__(self)` (line 33)

Instantiate AsyncFinalIteratorCallbackHandler.

Args:
    answer_prefix_tokens: Token sequence that prefixes the answer.
        Default is ["Final", "Answer", ":"]
    strip_tokens: Ignore white spaces and new lines when comparing
        answer_prefix_tokens to last tokens? (to determine if answer has been
        reached)
    stream_prefix: Should answer prefix itself also be streamed?

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_classic.callbacks.streaming_aiter.AsyncIteratorCallbackHandler`
- `langchain_core.outputs.LLMResult`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/callbacks/streaming_aiter_final_only_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
