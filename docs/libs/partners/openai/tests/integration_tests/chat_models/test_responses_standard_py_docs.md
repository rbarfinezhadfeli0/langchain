# Documentation: libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py

## File Metadata
- **Path**: `libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py`
- **Type**: .py
- **Size**: 4544 bytes (4.44 KB)
- **Lines**: 137
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Standard LangChain interface tests for Responses API"""

import base64
from pathlib import Path
from typing import cast

import httpx
import pytest
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from langchain_openai import ChatOpenAI
from tests.integration_tests.chat_models.test_base_standard import TestOpenAIStandard

REPO_ROOT_DIR = Path(__file__).parents[6]


class TestOpenAIResponses(TestOpenAIStandard):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatOpenAI

    @property
    def chat_model_params(self) -> dict:
        return {"model": "gpt-4o-mini", "use_responses_api": True}

    @property
    def supports_image_tool_message(self) -> bool:
        return True

    @pytest.mark.xfail(reason="Unsupported.")
    def test_stop_sequence(self, model: BaseChatModel) -> None:
        super().test_stop_sequence(model)

    def invoke_with_cache_read_input(self, *, stream: bool = False) -> AIMessage:
        with Path.open(REPO_ROOT_DIR / "README.md") as f:
            readme = f.read()

        input_ = f"""What's langchain? Here's the langchain README:

        {readme}
        """
        llm = ChatOpenAI(model="gpt-4.1-mini", use_responses_api=True)
        _invoke(llm, input_, stream)
        # invoke twice so first invocation is cached
        return _invoke(llm, input_, stream)

    def invoke_with_reasoning_output(self, *, stream: bool = False) -> AIMessage:
        llm = ChatOpenAI(
            model="o4-mini",
            reasoning={"effort": "medium", "summary": "auto"},
            use_responses_api=True,
        )
        input_ = "What was the 3rd highest building in 2000?"
        return _invoke(llm, input_, stream)

    @pytest.mark.flaky(retries=3, delay=1)
    def test_openai_pdf_inputs(self, model: BaseChatModel) -> None:
        """Test that the model can process PDF inputs."""
        super().test_openai_pdf_inputs(model)
        # Responses API additionally supports files via URL
        url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"

        message = HumanMessage(
            [
                {"type": "text", "text": "What is the document title, verbatim?"},
                {"type": "file", "url": url},
            ]
        )
        _ = model.invoke([message])

        # Test OpenAI Responses format
        message = HumanMessage(
            [
                {"type": "text", "text": "What is the document title, verbatim?"},
                {"type": "input_file", "file_url": url},
            ]
        )
        _ = model.invoke([message])

    @property
    def supports_pdf_tool_message(self) -> bool:
        # OpenAI requires a filename for PDF inputs
        # For now, we test with filename in OpenAI-specific tests
        return False

    def test_openai_pdf_tool_messages(self, model: BaseChatModel) -> None:
        """Test that the model can process PDF inputs in `ToolMessage` objects."""
        url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
        pdf_data = base64.b64encode(httpx.get(url).content).decode("utf-8")

        tool_message = ToolMessage(
            content_blocks=[
                {
                    "type": "file",
                    "base64": pdf_data,
                    "mime_type": "application/pdf",
                    "extras": {"filename": "my-pdf"},  # specify filename
                },
            ],
            tool_call_id="1",
            name="random_pdf",
        )

        messages = [
            HumanMessage(
                "Get a random PDF using the tool and relay the title verbatim."
            ),
            AIMessage(
                [],
                tool_calls=[
                    {
                        "type": "tool_call",
                        "id": "1",
                        "name": "random_pdf",
                        "args": {},
                    }
                ],
            ),
            tool_message,
        ]

        def random_pdf() -> str:
            """Return a random PDF."""
            return ""

        _ = model.bind_tools([random_pdf]).invoke(messages)


def _invoke(llm: ChatOpenAI, input_: str, stream: bool) -> AIMessage:
    if stream:
        full = None
        for chunk in llm.stream(input_):
            full = full + chunk if full else chunk  # type: ignore[operator]
        return cast(AIMessage, full)
    return cast(AIMessage, llm.invoke(input_))

```

---

## High-Level Overview

**Module Description:**
Standard LangChain interface tests for Responses API

**Summary:**
- **Imports**: 11 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 11 function definitions

---

## Detailed Walkthrough

### Classes

#### `TestOpenAIResponses` (line 18)

**Methods**: `chat_model_class`, `chat_model_params`, `supports_image_tool_message`, `test_stop_sequence`, `invoke_with_cache_read_input`, `invoke_with_reasoning_output`, `test_openai_pdf_inputs`, `supports_pdf_tool_message`, `test_openai_pdf_tool_messages`

### Functions

#### `_invoke(llm, input_, stream)` (line 130)

#### `chat_model_class(self)` (line 20)

#### `chat_model_params(self)` (line 24)

#### `supports_image_tool_message(self)` (line 28)

#### `test_stop_sequence(self, model)` (line 32)

#### `invoke_with_cache_read_input(self)` (line 35)

#### `invoke_with_reasoning_output(self)` (line 48)

#### `test_openai_pdf_inputs(self, model)` (line 58)

Test that the model can process PDF inputs.

#### `supports_pdf_tool_message(self)` (line 82)

#### `test_openai_pdf_tool_messages(self, model)` (line 87)

Test that the model can process PDF inputs in `ToolMessage` objects.

#### `random_pdf()` (line 123)

Return a random PDF.

### Dependencies

**Imported modules:**
- `base64`
- `httpx`
- `langchain_core.language_models.BaseChatModel`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.HumanMessage`
- `langchain_core.messages.ToolMessage`
- `langchain_openai.ChatOpenAI`
- `pathlib.Path`
- `pytest`
- `tests.integration_tests.chat_models.test_base_standard.TestOpenAIStandard`
- `typing.cast`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/partners/openai/tests/integration_tests/chat_models/test_responses_standard.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
