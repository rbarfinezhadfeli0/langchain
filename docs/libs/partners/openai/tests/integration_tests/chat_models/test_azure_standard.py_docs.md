# File Documentation: libs/partners/openai/tests/integration_tests/chat_models/test_azure_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/integration_tests/chat_models/test_azure_standard.py`
- **Filename**: `test_azure_standard.py`
- **Extension**: `.py`
- **Size**: 2,462 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/integration_tests/chat_models/test_azure_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests"""

import os

import pytest
from langchain_core.language_models import BaseChatModel
from langchain_tests.integration_tests import ChatModelIntegrationTests

from langchain_openai import AzureChatOpenAI

OPENAI_API_VERSION = os.environ.get("AZURE_OPENAI_API_VERSION", "")
OPENAI_API_BASE = os.environ.get("AZURE_OPENAI_API_BASE", "")


class TestAzureOpenAIStandard(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return AzureChatOpenAI

    @property
    def chat_model_params(self) -> dict:
        return {
            "deployment_name": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT_NAME"],
            "openai_api_version": OPENAI_API_VERSION,
            "azure_endpoint": OPENAI_API_BASE,
        }

    @property
    def supports_image_inputs(self) -> bool:
        return True

    @property
    def supports_image_urls(self) -> bool:
        return True

    @property
    def supports_json_mode(self) -> bool:
        return True


class TestAzureOpenAIResponses(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return AzureChatOpenAI

    @property
    def chat_model_params(self) -> dict:
        return {
            "deployment_name": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT_NAME"],
            "openai_api_version": OPENAI_API_VERSION,
            "azure_endpoint": OPENAI_API_BASE,
            "use_responses_api": True,
        }

    @property
    def supports_image_inputs(self) -> bool:
        return True

    @property
    def supports_image_urls(self) -> bool:
        return True

    @property
    def supports_json_mode(self) -> bool:
        return True

    @pytest.mark.xfail(reason="Unsupported.")
    def test_stop_sequence(self, model: BaseChatModel) -> None:
        super().test_stop_sequence(model)


class TestAzureOpenAIStandardLegacy(ChatModelIntegrationTests):
    """Test a legacy model."""

    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return AzureChatOpenAI

    @property
    def chat_model_params(self) -> dict:
        return {
            "deployment_name": os.environ["AZURE_OPENAI_LEGACY_CHAT_DEPLOYMENT_NAME"],
            "openai_api_version": OPENAI_API_VERSION,
            "azure_endpoint": OPENAI_API_BASE,
        }

    @property
    def structured_output_kwargs(self) -> dict:
        return {"method": "function_calling"}

```

## High-Level Overview

**File**: `libs/partners/openai/tests/integration_tests/chat_models/test_azure_standard.py`

This file contains 90 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `pytest`
- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.integration_tests import ChatModelIntegrationTests`
- `langchain_openai import AzureChatOpenAI`

#### Classes

This file defines the following classes:

- `TestAzureOpenAIStandard`
- `TestAzureOpenAIResponses`
- `TestAzureOpenAIStandardLegacy`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/openai/tests/integration_tests/chat_models/test_azure_standard.py](../../../../../../libs/partners/openai/tests/integration_tests/chat_models/test_azure_standard.py)
- **Keyword Index**: [test_azure_standard.py_kw.md](./test_azure_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

