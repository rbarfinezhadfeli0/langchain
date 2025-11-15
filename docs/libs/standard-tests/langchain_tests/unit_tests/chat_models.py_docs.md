# File Documentation: libs/standard-tests/langchain_tests/unit_tests/chat_models.py

## File Metadata

- **Path**: `libs/standard-tests/langchain_tests/unit_tests/chat_models.py`
- **Filename**: `chat_models.py`
- **Extension**: `.py`
- **Size**: 35,481 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/langchain_tests/unit_tests/chat_models.py`.

## Original Source

```py
""":autodoc-options: autoproperty."""

from __future__ import annotations

import inspect
import os
from abc import abstractmethod
from typing import TYPE_CHECKING, Any, Literal
from unittest import mock

import pytest
from langchain_core.language_models import BaseChatModel
from langchain_core.load import dumpd, load
from langchain_core.runnables import RunnableBinding
from langchain_core.tools import BaseTool, tool
from pydantic import BaseModel, Field, SecretStr
from pydantic.v1 import BaseModel as BaseModelV1
from pydantic.v1 import Field as FieldV1
from pydantic.v1 import ValidationError as ValidationErrorV1

from langchain_tests.base import BaseStandardTests
from langchain_tests.utils.pydantic import PYDANTIC_MAJOR_VERSION

if TYPE_CHECKING:
    from pytest_benchmark.fixture import (  # type: ignore[import-untyped]
        BenchmarkFixture,
    )
    from syrupy.assertion import SnapshotAssertion


def generate_schema_pydantic_v1_from_2() -> Any:
    """Use to generate a schema from v1 namespace in pydantic 2."""
    if PYDANTIC_MAJOR_VERSION != 2:
        msg = "This function is only compatible with Pydantic v2."
        raise AssertionError(msg)

    class PersonB(BaseModelV1):
        """Record attributes of a person."""

        name: str = FieldV1(..., description="The name of the person.")
        age: int = FieldV1(..., description="The age of the person.")

    return PersonB


def generate_schema_pydantic() -> Any:
    """Works with either pydantic 1 or 2."""

    class PersonA(BaseModel):
        """Record attributes of a person."""

        name: str = Field(..., description="The name of the person.")
        age: int = Field(..., description="The age of the person.")

    return PersonA


TEST_PYDANTIC_MODELS = [generate_schema_pydantic()]

if PYDANTIC_MAJOR_VERSION == 2:
    TEST_PYDANTIC_MODELS.append(generate_schema_pydantic_v1_from_2())


class ChatModelTests(BaseStandardTests):
    """Base class for chat model tests."""

    @property
    @abstractmethod
    def chat_model_class(self) -> type[BaseChatModel]:
        """The chat model class to test, e.g., `ChatParrotLink`."""
        ...

    @property
    def chat_model_params(self) -> dict:
        """Initialization parameters for the chat model."""
        return {}

    @property
    def standard_chat_model_params(self) -> dict:
        """Standard chat model parameters."""
        return {
            "temperature": 0,
            "max_tokens": 100,
            "timeout": 60,
            "stop": [],
            "max_retries": 2,
        }

    @pytest.fixture
    def model(self, request: Any) -> BaseChatModel:
        """Model fixture."""
        extra_init_params = getattr(request, "param", None) or {}
        return self.chat_model_class(
            **{
                **self.standard_chat_model_params,
                **self.chat_model_params,
                **extra_init_params,
            },
        )

    @pytest.fixture
    def my_adder_tool(self) -> BaseTool:
        """Adder tool fixture."""

        @tool
        def my_adder_tool(a: int, b: int) -> int:
            """Tool that adds two integers.

            Takes two integers, a and b, and returns their sum.
            """
            return a + b

        return my_adder_tool

    @property
    def has_tool_calling(self) -> bool:
        """Whether the model supports tool calling."""
        return self.chat_model_class.bind_tools is not BaseChatModel.bind_tools

    @property
    def tool_choice_value(self) -> str | None:
        """(None or str) to use for tool choice when used in tests."""
        return None

    @property
    def has_tool_choice(self) -> bool:
        """Whether the model supports tool calling."""
        bind_tools_params = inspect.signature(
            self.chat_model_class.bind_tools
        ).parameters
        return "tool_choice" in bind_tools_params

    @property
    def has_structured_output(self) -> bool:
        """Whether the chat model supports structured output."""
        return (
            self.chat_model_class.with_structured_output
            is not BaseChatModel.with_structured_output
        ) or self.has_tool_calling

    @property
    def structured_output_kwargs(self) -> dict:
        """If specified, additional kwargs for `with_structured_output`."""
        return {}

    @property
    def supports_json_mode(self) -> bool:
        """Whether the chat model supports JSON mode."""
        return False

    @property
    def supports_image_inputs(self) -> bool:
        """Supports image inputs.

        Whether the chat model supports image inputs, defaults to
        `False`.

        """
        return False

    @property
    def supports_image_urls(self) -> bool:
        """Supports image inputs from URLs.

        Whether the chat model supports image inputs from URLs, defaults to
        `False`.

        """
        return False

    @property
    def supports_pdf_inputs(self) -> bool:
        """Whether the chat model supports PDF inputs, defaults to `False`."""
        return False

    @property
    def supports_audio_inputs(self) -> bool:
        """Supports audio inputs.

        Whether the chat model supports audio inputs, defaults to `False`.

        """
        return False

    @property
    def supports_video_inputs(self) -> bool:
        """Supports video inputs.

        Whether the chat model supports video inputs, defaults to `False`.

        No current tests are written for this feature.
        """
        return False

    @property
    def returns_usage_metadata(self) -> bool:
        """Returns usage metadata.

        Whether the chat model returns usage metadata on invoke and streaming
        responses.

        """
        return True

    @property
    def supports_anthropic_inputs(self) -> bool:
        """Whether the chat model supports Anthropic-style inputs."""
        return False

    @property
    def supports_image_tool_message(self) -> bool:
        """Supports image `ToolMessage` objects.

        Whether the chat model supports `ToolMessage` objects that include image
        content.
        """
        return False

    @property
    def supports_pdf_tool_message(self) -> bool:
        """Supports PDF `ToolMessage` objects.

        Whether the chat model supports `ToolMessage` objects that include PDF
        content.
        """
        return False

    @property
    def enable_vcr_tests(self) -> bool:
        """Whether to enable VCR tests for the chat model.

        !!! warning
            See `enable_vcr_tests` dropdown `above <ChatModelTests>` for more
            information.
        """
        return False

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
        """Supported usage metadata details.

        What usage metadata details are emitted in invoke and stream. Only needs to be
        overridden if these details are returned by the model.
        """
        return {"invoke": [], "stream": []}


class ChatModelUnitTests(ChatModelTests):
    '''Base class for chat model unit tests.

    Test subclasses must implement the `chat_model_class` and
    `chat_model_params` properties to specify what model to test and its
    initialization parameters.

    ```python
    from typing import Type

    from langchain_tests.unit_tests import ChatModelUnitTests
    from my_package.chat_models import MyChatModel


    class TestMyChatModelUnit(ChatModelUnitTests):
        @property
        def chat_model_class(self) -> Type[MyChatModel]:
            # Return the chat model class to test here
            return MyChatModel

        @property
        def chat_model_params(self) -> dict:
            # Return initialization parameters for the model.
            return {"model": "model-001", "temperature": 0}
    ```

    !!! note
        API references for individual test methods include troubleshooting tips.


    Test subclasses **must** implement the following two properties:

    `chat_model_class`: The chat model class to test, e.g., `ChatParrotLink`.

    ```python
    @property
    def chat_model_class(self) -> Type[ChatParrotLink]:
        return ChatParrotLink
    ```

    `chat_model_params`: Initialization parameters for the chat model.

    ```python
    @property
    def chat_model_params(self) -> dict:
        return {"model": "bird-brain-001", "temperature": 0}
    ```

    In addition, test subclasses can control what features are tested (such as tool
    calling or multi-modality) by selectively overriding the following properties.

    Expand to see details:

    ??? info "`has_tool_calling`"

        Boolean property indicating whether the chat model supports tool calling.

        By default, this is determined by whether the chat model's `bind_tools` method
        is overridden. It typically does not need to be overridden on the test class.

        ```python "Example override"
        @property
        def has_tool_calling(self) -> bool:
            return True
        ```

    ??? info "`tool_choice_value`"

        Value to use for tool choice when used in tests.

        !!! warning
            Deprecated since version 0.3.15.
            This property will be removed in version 0.3.20. If a model does not
            support forcing tool calling, override the `has_tool_choice` property to
            return `False`. Otherwise, models should accept values of `'any'` or
            the name of a tool in `tool_choice`.

        ```python
        @property
        def tool_choice_value(self) -> str | None:
            return "any"
        ```

    ??? info "`has_tool_choice`"

        Boolean property indicating whether the chat model supports forcing tool
        calling via a `tool_choice` parameter.

        By default, this is determined by whether the parameter is included in the
        signature for the corresponding `bind_tools` method.

        If `True`, the minimum requirement for this feature is that
        `tool_choice="any"` will force a tool call, and `tool_choice=<tool name>`
        will force a call to a specific tool.

        ```python "Example override"
        @property
        def has_tool_choice(self) -> bool:
            return False
        ```

    ??? info "`has_structured_output`"

        Boolean property indicating whether the chat model supports structured
        output.

        By default, this is determined by whether the chat model overrides the
        `with_structured_output` or `bind_tools` methods. If the base
        implementations are intended to be used, this method should be overridden.

        See: https://docs.langchain.com/oss/python/langchain/structured-output

        ```python
        @property
        def has_structured_output(self) -> bool:
            return True
        ```

    ??? info "`structured_output_kwargs`"

        Dict property that can be used to specify additional kwargs for
        `with_structured_output`.

        Useful for testing different models.

        ```python
        @property
        def structured_output_kwargs(self) -> dict:
            return {"method": "function_calling"}
        ```

    ??? info "`supports_json_mode`"

        Boolean property indicating whether the chat model supports JSON mode in
        `with_structured_output`.

        See: https://docs.langchain.com/oss/python/langchain/structured-output

        ```python
        @property
        def supports_json_mode(self) -> bool:
            return True
        ```

    ??? info "`supports_image_inputs`"

        Boolean property indicating whether the chat model supports image inputs.

        Defaults to `False`.

        If set to `True`, the chat model will be tested using the LangChain
        `ImageContentBlock` format:

        ```python
        {
            "type": "image",
            "base64": "<base64 image data>",
            "mime_type": "image/jpeg",  # or appropriate MIME type
        }
        ```

        In addition to OpenAI Chat Completions `image_url` blocks:

        ```python
        {
            "type": "image_url",
            "image_url": {"url": f"data:image/jpeg;base64,{image_data}"},
        }
        ```

        See https://docs.langchain.com/oss/python/langchain/models#multimodal

        ```python
        @property
        def supports_image_inputs(self) -> bool:
            return True
        ```

    ??? info "`supports_image_urls`"

        Boolean property indicating whether the chat model supports image inputs from
        URLs.

        Defaults to `False`.

        If set to `True`, the chat model will be tested using content blocks of the
        form.

        ```python
        {
            "type": "image",
            "url": "https://...",
        }
        ```

        See https://docs.langchain.com/oss/python/langchain/models#multimodal

        ```python
        @property
        def supports_image_urls(self) -> bool:
            return True
        ```

    ??? info "`supports_pdf_inputs`"

        Boolean property indicating whether the chat model supports PDF inputs.

        Defaults to `False`.

        If set to `True`, the chat model will be tested using the LangChain
        `FileContentBlock` format:

        ```python
        {
            "type": "file",
            "base64": "<base64 file data>",
            "mime_type": "application/pdf",
        }
        ```

        See https://docs.langchain.com/oss/python/langchain/models#multimodal

        ```python
        @property
        def supports_pdf_inputs(self) -> bool:
            return True
        ```

    ??? info "`supports_audio_inputs`"

        Boolean property indicating whether the chat model supports audio inputs.

        Defaults to `False`.

        If set to `True`, the chat model will be tested using the LangChain
        `AudioContentBlock` format:

        ```python
        {
            "type": "audio",
```

*(Showing first 500 of 1090 lines)*

## High-Level Overview

**File**: `libs/standard-tests/langchain_tests/unit_tests/chat_models.py`

This file contains 1,090 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `inspect`
- `os`
- `abc import abstractmethod`
- `typing import TYPE_CHECKING, Any, Literal`
- `unittest import mock`
- `pytest`
- `langchain_core.language_models import BaseChatModel`
- `langchain_core.load import dumpd, load`
- `langchain_core.runnables import RunnableBinding`
- `langchain_core.tools import BaseTool, tool`
- `pydantic import BaseModel, Field, SecretStr`
- `pydantic.v1 import BaseModel as BaseModelV1`
- `pydantic.v1 import Field as FieldV1`
- `pydantic.v1 import ValidationError as ValidationErrorV1`
- `langchain_tests.base import BaseStandardTests`
- `langchain_tests.utils.pydantic import PYDANTIC_MAJOR_VERSION`

#### Classes

This file defines the following classes:

- `ChatModelTests`
- `ChatModelUnitTests`

#### Functions

This file defines the following functions:

- `generate_schema_pydantic_v1_from_2()`
- `generate_schema_pydantic()`

#### Documentation

This file contains 34 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/langchain_tests/unit_tests/chat_models.py](../../../../libs/standard-tests/langchain_tests/unit_tests/chat_models.py)
- **Keyword Index**: [chat_models.py_kw.md](./chat_models.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

