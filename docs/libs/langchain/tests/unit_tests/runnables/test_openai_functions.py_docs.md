# File Documentation: libs/langchain/tests/unit_tests/runnables/test_openai_functions.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/runnables/test_openai_functions.py`
- **Filename**: `test_openai_functions.py`
- **Extension**: `.py`
- **Size**: 3,007 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/runnables/test_openai_functions.py`.

## Original Source

```py
from typing import Any

from langchain_core.callbacks.manager import CallbackManagerForLLMRun
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from pytest_mock import MockerFixture
from syrupy.assertion import SnapshotAssertion
from typing_extensions import override

from langchain_classic.runnables.openai_functions import OpenAIFunctionsRouter


class FakeChatOpenAI(BaseChatModel):
    @property
    def _llm_type(self) -> str:
        return "fake-openai-chat-model"

    @override
    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> ChatResult:
        return ChatResult(
            generations=[
                ChatGeneration(
                    message=AIMessage(
                        content="",
                        additional_kwargs={
                            "function_call": {
                                "name": "accept",
                                "arguments": '{\n  "draft": "turtles"\n}',
                            },
                        },
                    ),
                ),
            ],
        )


def test_openai_functions_router(
    snapshot: SnapshotAssertion,
    mocker: MockerFixture,
) -> None:
    revise = mocker.Mock(
        side_effect=lambda kw: f"Revised draft: no more {kw['notes']}!",
    )
    accept = mocker.Mock(side_effect=lambda kw: f"Accepted draft: {kw['draft']}!")

    router = OpenAIFunctionsRouter(
        {
            "revise": revise,
            "accept": accept,
        },
        functions=[
            {
                "name": "revise",
                "description": "Sends the draft for revision.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "notes": {
                            "type": "string",
                            "description": "The editor's notes to guide the revision.",
                        },
                    },
                },
            },
            {
                "name": "accept",
                "description": "Accepts the draft.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "draft": {
                            "type": "string",
                            "description": "The draft to accept.",
                        },
                    },
                },
            },
        ],
    )

    model = FakeChatOpenAI()

    chain = model.bind(functions=router.functions) | router

    assert router.functions == snapshot

    assert chain.invoke("Something about turtles?") == "Accepted draft: turtles!"

    revise.assert_not_called()
    accept.assert_called_once_with({"draft": "turtles"})

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/runnables/test_openai_functions.py`

This file contains 98 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.callbacks.manager import CallbackManagerForLLMRun`
- `langchain_core.language_models.chat_models import BaseChatModel`
- `langchain_core.messages import AIMessage, BaseMessage`
- `langchain_core.outputs import ChatGeneration, ChatResult`
- `pytest_mock import MockerFixture`
- `syrupy.assertion import SnapshotAssertion`
- `typing_extensions import override`
- `langchain_classic.runnables.openai_functions import OpenAIFunctionsRouter`

#### Classes

This file defines the following classes:

- `FakeChatOpenAI`

#### Functions

This file defines the following functions:

- `test_openai_functions_router(
    snapshot: SnapshotAssertion,
    mocker: MockerFixture,
)`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/runnables/test_openai_functions.py](../../../../../libs/langchain/tests/unit_tests/runnables/test_openai_functions.py)
- **Keyword Index**: [test_openai_functions.py_kw.md](./test_openai_functions.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

