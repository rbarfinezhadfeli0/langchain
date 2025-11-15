# File Documentation: libs/langchain/tests/integration_tests/chat_models/test_base.py

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/chat_models/test_base.py`
- **Filename**: `test_base.py`
- **Extension**: `.py`
- **Size**: 1,783 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/integration_tests/chat_models/test_base.py`.

## Original Source

```py
from typing import cast

import pytest
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableConfig
from langchain_tests.integration_tests import ChatModelIntegrationTests
from pydantic import BaseModel

from langchain_classic.chat_models import init_chat_model


class Multiply(BaseModel):
    """Product of two ints."""

    x: int
    y: int


@pytest.mark.requires("langchain_openai", "langchain_anthropic")
async def test_init_chat_model_chain() -> None:
    model = init_chat_model("gpt-4o", configurable_fields="any", config_prefix="bar")
    model_with_tools = model.bind_tools([Multiply])

    model_with_config = model_with_tools.with_config(
        RunnableConfig(tags=["foo"]),
        configurable={"bar_model": "claude-sonnet-4-5-20250929"},
    )
    prompt = ChatPromptTemplate.from_messages([("system", "foo"), ("human", "{input}")])
    chain = prompt | model_with_config
    output = chain.invoke({"input": "bar"})
    assert isinstance(output, AIMessage)
    events = [
        event async for event in chain.astream_events({"input": "bar"}, version="v2")
    ]
    assert events


class TestStandard(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return cast("type[BaseChatModel]", init_chat_model)

    @property
    def chat_model_params(self) -> dict:
        return {"model": "gpt-4o", "configurable_fields": "any"}

    @property
    def supports_image_inputs(self) -> bool:
        return True

    @property
    def has_tool_calling(self) -> bool:
        return True

    @property
    def has_structured_output(self) -> bool:
        return True

```

## High-Level Overview

**File**: `libs/langchain/tests/integration_tests/chat_models/test_base.py`

This file contains 60 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import cast`
- `pytest`
- `langchain_core.language_models import BaseChatModel`
- `langchain_core.messages import AIMessage`
- `langchain_core.prompts import ChatPromptTemplate`
- `langchain_core.runnables import RunnableConfig`
- `langchain_tests.integration_tests import ChatModelIntegrationTests`
- `pydantic import BaseModel`
- `langchain_classic.chat_models import init_chat_model`

#### Classes

This file defines the following classes:

- `Multiply`
- `TestStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/integration_tests/chat_models/test_base.py](../../../../../libs/langchain/tests/integration_tests/chat_models/test_base.py)
- **Keyword Index**: [test_base.py_kw.md](./test_base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

