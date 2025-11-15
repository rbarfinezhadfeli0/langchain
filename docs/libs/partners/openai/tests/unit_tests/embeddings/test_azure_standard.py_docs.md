# File Documentation: libs/partners/openai/tests/unit_tests/embeddings/test_azure_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/embeddings/test_azure_standard.py`
- **Filename**: `test_azure_standard.py`
- **Extension**: `.py`
- **Size**: 1,242 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/embeddings/test_azure_standard.py`.

## Original Source

```py
from langchain_core.embeddings import Embeddings
from langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests

from langchain_openai import AzureOpenAIEmbeddings


class TestAzureOpenAIStandard(EmbeddingsUnitTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return AzureOpenAIEmbeddings

    @property
    def embedding_model_params(self) -> dict:
        return {"api_key": "api_key", "azure_endpoint": "https://endpoint.com"}

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "AZURE_OPENAI_API_KEY": "api_key",
                "AZURE_OPENAI_ENDPOINT": "https://endpoint.com",
                "AZURE_OPENAI_AD_TOKEN": "token",
                "OPENAI_ORG_ID": "org_id",
                "OPENAI_API_VERSION": "yyyy-mm-dd",
                "OPENAI_API_TYPE": "type",
            },
            {},
            {
                "openai_api_key": "api_key",
                "azure_endpoint": "https://endpoint.com",
                "azure_ad_token": "token",
                "openai_organization": "org_id",
                "openai_api_version": "yyyy-mm-dd",
                "openai_api_type": "type",
            },
        )

```

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/embeddings/test_azure_standard.py`

This file contains 37 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings import Embeddings`
- `langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests`
- `langchain_openai import AzureOpenAIEmbeddings`

#### Classes

This file defines the following classes:

- `TestAzureOpenAIStandard`

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/embeddings/test_azure_standard.py](../../../../../../libs/partners/openai/tests/unit_tests/embeddings/test_azure_standard.py)
- **Keyword Index**: [test_azure_standard.py_kw.md](./test_azure_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

