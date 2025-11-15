# Documentation: libs/core/tests/unit_tests/prompts/test_structured.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/prompts/test_structured.py`
- **Type**: .py
- **Size**: 4405 bytes (4.30 KB)
- **Lines**: 140
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from functools import partial
from inspect import isclass
from typing import Any, cast

import pytest
from pydantic import BaseModel
from typing_extensions import override

from langchain_core.language_models import FakeListChatModel
from langchain_core.load.dump import dumps
from langchain_core.load.load import loads
from langchain_core.messages import HumanMessage
from langchain_core.prompts.structured import StructuredPrompt
from langchain_core.runnables.base import Runnable, RunnableLambda
from langchain_core.utils.mustache import ChevronError
from langchain_core.utils.pydantic import is_basemodel_subclass


def _fake_runnable(
    _: Any, *, schema: dict | type[BaseModel], value: Any = 42, **_kwargs: Any
) -> BaseModel | dict:
    if isclass(schema) and is_basemodel_subclass(schema):
        return schema(name="yo", value=value)
    params = cast("dict", schema)["parameters"]
    return {k: 1 if k != "value" else value for k, v in params.items()}


class FakeStructuredChatModel(FakeListChatModel):
    """Fake chat model for testing purposes."""

    @override
    def with_structured_output(
        self, schema: dict | type[BaseModel], **kwargs: Any
    ) -> Runnable:
        return RunnableLambda(partial(_fake_runnable, schema=schema, **kwargs))

    @property
    def _llm_type(self) -> str:
        return "fake-messages-list-chat-model"


def test_structured_prompt_pydantic() -> None:
    class OutputSchema(BaseModel):
        name: str
        value: int

    prompt = StructuredPrompt(
        [
            ("human", "I'm very structured, how about you?"),
        ],
        OutputSchema,
    )

    model = FakeStructuredChatModel(responses=[])

    chain = prompt | model

    assert chain.invoke({"hello": "there"}) == OutputSchema(name="yo", value=42)  # type: ignore[comparison-overlap]


def test_structured_prompt_dict() -> None:
    prompt = StructuredPrompt(
        [
            ("human", "I'm very structured, how about you?"),
        ],
        {
            "name": "yo",
            "description": "a structured output",
            "parameters": {
                "name": {"type": "string"},
                "value": {"type": "integer"},
            },
        },
    )

    model = FakeStructuredChatModel(responses=[])

    chain = prompt | model

    assert chain.invoke({"hello": "there"}) == {"name": 1, "value": 42}  # type: ignore[comparison-overlap]

    assert loads(dumps(prompt)).model_dump() == prompt.model_dump()

    chain = loads(dumps(prompt)) | model

    assert chain.invoke({"hello": "there"}) == {"name": 1, "value": 42}


def test_structured_prompt_kwargs() -> None:
    prompt = StructuredPrompt(
        [
            ("human", "I'm very structured, how about you?"),
        ],
        {
            "name": "yo",
            "description": "a structured output",
            "parameters": {
                "name": {"type": "string"},
                "value": {"type": "integer"},
            },
        },
        value=7,
    )
    model = FakeStructuredChatModel(responses=[])
    chain = prompt | model
    assert chain.invoke({"hello": "there"}) == {"name": 1, "value": 7}  # type: ignore[comparison-overlap]
    assert loads(dumps(prompt)).model_dump() == prompt.model_dump()
    chain = loads(dumps(prompt)) | model
    assert chain.invoke({"hello": "there"}) == {"name": 1, "value": 7}

    class OutputSchema(BaseModel):
        name: str
        value: int

    prompt = StructuredPrompt(
        [("human", "I'm very structured, how about you?")], OutputSchema, value=7
    )

    model = FakeStructuredChatModel(responses=[])

    chain = prompt | model

    assert chain.invoke({"hello": "there"}) == OutputSchema(name="yo", value=7)  # type: ignore[comparison-overlap]


def test_structured_prompt_template_format() -> None:
    prompt = StructuredPrompt(
        [("human", "hi {{person.name}}")], schema={}, template_format="mustache"
    )
    assert prompt.messages[0].prompt.template_format == "mustache"  # type: ignore[union-attr, union-attr]
    assert prompt.input_variables == ["person"]
    assert prompt.invoke({"person": {"name": "foo"}}).to_messages() == [
        HumanMessage("hi foo")
    ]


def test_structured_prompt_template_empty_vars() -> None:
    with pytest.raises(ChevronError, match="empty tag"):
        StructuredPrompt([("human", "hi {{}}")], schema={}, template_format="mustache")

```

---

## High-Level Overview

**Module Description:**
Fake chat model for testing purposes.

**Summary:**
- **Imports**: 16 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 8 function definitions

---

## Detailed Walkthrough

### Classes

#### `FakeStructuredChatModel` (line 28)

Fake chat model for testing purposes.

**Methods**: `with_structured_output`, `_llm_type`

#### `OutputSchema` (line 43)

#### `OutputSchema` (line 111)

### Functions

#### `_fake_runnable(_)` (line 19)

#### `test_structured_prompt_pydantic()` (line 42)

#### `test_structured_prompt_dict()` (line 61)

#### `test_structured_prompt_kwargs()` (line 89)

#### `test_structured_prompt_template_format()` (line 126)

#### `test_structured_prompt_template_empty_vars()` (line 137)

#### `with_structured_output(self, schema)` (line 32)

#### `_llm_type(self)` (line 38)

### Dependencies

**Imported modules:**
- `functools.partial`
- `inspect.isclass`
- `langchain_core.language_models.FakeListChatModel`
- `langchain_core.load.dump.dumps`
- `langchain_core.load.load.loads`
- `langchain_core.messages.HumanMessage`
- `langchain_core.prompts.structured.StructuredPrompt`
- `langchain_core.runnables.base.Runnable`
- `langchain_core.runnables.base.RunnableLambda`
- `langchain_core.utils.mustache.ChevronError`
- `langchain_core.utils.pydantic.is_basemodel_subclass`
- `pydantic.BaseModel`
- `pytest`
- `typing.Any`
- `typing.cast`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/core/tests/unit_tests/prompts/test_structured.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
