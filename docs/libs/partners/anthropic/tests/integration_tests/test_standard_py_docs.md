# Documentation: libs/partners/anthropic/tests/integration_tests/test_standard.py

## File Metadata
- **Path**: `libs/partners/anthropic/tests/integration_tests/test_standard.py`
- **Type**: .py
- **Size**: 4273 bytes (4.17 KB)
- **Lines**: 158
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Standard LangChain interface tests."""

from pathlib import Path
from typing import Literal, cast

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessageChunk
from langchain_tests.integration_tests import ChatModelIntegrationTests

from langchain_anthropic import ChatAnthropic

REPO_ROOT_DIR = Path(__file__).parents[5]

MODEL = "claude-3-5-haiku-20241022"


class TestAnthropicStandard(ChatModelIntegrationTests):
    """Use standard chat model integration tests against the `ChatAnthropic` class."""

    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatAnthropic

    @property
    def chat_model_params(self) -> dict:
        return {"model": MODEL}

    @property
    def supports_image_inputs(self) -> bool:
        return True

    @property
    def supports_image_urls(self) -> bool:
        return True

    @property
    def supports_pdf_inputs(self) -> bool:
        return True

    @property
    def supports_image_tool_message(self) -> bool:
        return True

    @property
    def supports_pdf_tool_message(self) -> bool:
        return True

    @property
    def supports_anthropic_inputs(self) -> bool:
        return True

    @property
    def enable_vcr_tests(self) -> bool:
        return True

    @property
    def supported_usage_metadata_details(
        self,
    ) -> dict[
        Literal["invoke", "stream"],
        list[
            Literal[
                "audio_input",
                "audio_output",
                "reasoning_output",
                "cache_read_input",
                "cache_creation_input",
            ]
        ],
    ]:
        return {
            "invoke": ["cache_read_input", "cache_creation_input"],
            "stream": ["cache_read_input", "cache_creation_input"],
        }

    def invoke_with_cache_creation_input(self, *, stream: bool = False) -> AIMessage:
        llm = ChatAnthropic(
            model=MODEL,  # type: ignore[call-arg]
        )
        with Path.open(REPO_ROOT_DIR / "README.md") as f:
            readme = f.read()

        input_ = f"""What's langchain? Here's the langchain README:

        {readme}
        """
        return _invoke(
            llm,
            [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": input_,
                            "cache_control": {"type": "ephemeral"},
                        },
                    ],
                },
            ],
            stream,
        )

    def invoke_with_cache_read_input(self, *, stream: bool = False) -> AIMessage:
        llm = ChatAnthropic(
            model=MODEL,  # type: ignore[call-arg]
        )
        with Path.open(REPO_ROOT_DIR / "README.md") as f:
            readme = f.read()

        input_ = f"""What's langchain? Here's the langchain README:

        {readme}
        """

        # invoke twice so first invocation is cached
        _invoke(
            llm,
            [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": input_,
                            "cache_control": {"type": "ephemeral"},
                        },
                    ],
                },
            ],
            stream,
        )
        return _invoke(
            llm,
            [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": input_,
                            "cache_control": {"type": "ephemeral"},
                        },
                    ],
                },
            ],
            stream,
        )


def _invoke(llm: ChatAnthropic, input_: list, stream: bool) -> AIMessage:  # noqa: FBT001
    if stream:
        full = None
        for chunk in llm.stream(input_):
            full = cast("BaseMessageChunk", chunk) if full is None else full + chunk
        return cast("AIMessage", full)
    return cast("AIMessage", llm.invoke(input_))

```

---

## High-Level Overview

**Module Description:**
Standard LangChain interface tests.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 13 function definitions

---

## Detailed Walkthrough

### Classes

#### `TestAnthropicStandard` (line 17)

Use standard chat model integration tests against the `ChatAnthropic` class.

**Methods**: `chat_model_class`, `chat_model_params`, `supports_image_inputs`, `supports_image_urls`, `supports_pdf_inputs`, `supports_image_tool_message`, `supports_pdf_tool_message`, `supports_anthropic_inputs`, `enable_vcr_tests`, `supported_usage_metadata_details`, `invoke_with_cache_creation_input`, `invoke_with_cache_read_input`

### Functions

#### `_invoke(llm, input_, stream)` (line 151)

#### `chat_model_class(self)` (line 21)

#### `chat_model_params(self)` (line 25)

#### `supports_image_inputs(self)` (line 29)

#### `supports_image_urls(self)` (line 33)

#### `supports_pdf_inputs(self)` (line 37)

#### `supports_image_tool_message(self)` (line 41)

#### `supports_pdf_tool_message(self)` (line 45)

#### `supports_anthropic_inputs(self)` (line 49)

#### `enable_vcr_tests(self)` (line 53)

#### `supported_usage_metadata_details(self)` (line 57)

#### `invoke_with_cache_creation_input(self)` (line 76)

#### `invoke_with_cache_read_input(self)` (line 104)

### Dependencies

**Imported modules:**
- `langchain_anthropic.ChatAnthropic`
- `langchain_core.language_models.BaseChatModel`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.BaseMessageChunk`
- `langchain_tests.integration_tests.ChatModelIntegrationTests`
- `pathlib.Path`
- `typing.Literal`
- `typing.cast`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/partners/anthropic/tests/integration_tests/test_standard.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
