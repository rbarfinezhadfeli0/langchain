# Documentation: libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py`
- **Type**: .py
- **Size**: 3506 bytes (3.42 KB)
- **Lines**: 97
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Callback Handler streams to stdout on new llm token."""

import sys
from typing import Any

from langchain_core.callbacks import StreamingStdOutCallbackHandler
from typing_extensions import override

DEFAULT_ANSWER_PREFIX_TOKENS = ["Final", "Answer", ":"]


class FinalStreamingStdOutCallbackHandler(StreamingStdOutCallbackHandler):
    """Callback handler for streaming in agents.

    Only works with agents using LLMs that support streaming.

    Only the final output of the agent will be streamed.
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
        """Instantiate FinalStreamingStdOutCallbackHandler.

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
    def on_llm_start(
        self,
        serialized: dict[str, Any],
        prompts: list[str],
        **kwargs: Any,
    ) -> None:
        """Run when LLM starts running."""
        self.answer_reached = False

    @override
    def on_llm_new_token(self, token: str, **kwargs: Any) -> None:
        """Run on new LLM token. Only available when streaming is enabled."""
        # Remember the last n tokens, where n = len(answer_prefix_tokens)
        self.append_to_last_tokens(token)

        # Check if the last n tokens match the answer_prefix_tokens list ...
        if self.check_if_answer_reached():
            self.answer_reached = True
            if self.stream_prefix:
                for t in self.last_tokens:
                    sys.stdout.write(t)
                sys.stdout.flush()
            return

        # ... if yes, then print tokens from now on
        if self.answer_reached:
            sys.stdout.write(token)
            sys.stdout.flush()

```

---

## High-Level Overview

**Module Description:**
Callback Handler streams to stdout on new llm token.

**Summary:**
- **Imports**: 4 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Classes

#### `FinalStreamingStdOutCallbackHandler` (line 12)

Callback handler for streaming in agents.

Only works with agents using LLMs that support streaming.

Only the final output of the agent will be streamed.

**Methods**: `append_to_last_tokens`, `check_if_answer_reached`, `__init__`, `on_llm_start`, `on_llm_new_token`

### Functions

#### `append_to_last_tokens(self, token)` (line 20)

Append token to the last tokens.

#### `check_if_answer_reached(self)` (line 28)

Check if the answer has been reached.

#### `__init__(self)` (line 34)

Instantiate FinalStreamingStdOutCallbackHandler.

Args:
    answer_prefix_tokens: Token sequence that prefixes the answer.
        Default is ["Final", "Answer", ":"]
    strip_tokens: Ignore white spaces and new lines when comparing
        answer_prefix_tokens to last tokens? (to determine if answer has been
        reached)
    stream_prefix: Should answer prefix itself also be streamed?

#### `on_llm_start(self, serialized, prompts)` (line 69)

Run when LLM starts running.

#### `on_llm_new_token(self, token)` (line 79)

Run on new LLM token. Only available when streaming is enabled.

### Dependencies

**Imported modules:**
- `langchain_core.callbacks.StreamingStdOutCallbackHandler`
- `sys`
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

Look for tests in: `libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
