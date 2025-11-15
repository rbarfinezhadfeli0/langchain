# File Documentation: libs/partners/openai/tests/unit_tests/embeddings/test_base_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/embeddings/test_base_standard.py`
- **Filename**: `test_base_standard.py`
- **Extension**: `.py`
- **Size**: 916 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/embeddings/test_base_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests"""

from langchain_core.embeddings import Embeddings
from langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests

from langchain_openai import OpenAIEmbeddings


class TestOpenAIStandard(EmbeddingsUnitTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return OpenAIEmbeddings

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "OPENAI_API_KEY": "api_key",
                "OPENAI_ORG_ID": "org_id",
                "OPENAI_API_BASE": "api_base",
                "OPENAI_PROXY": "https://proxy.com",
            },
            {},
            {
                "openai_api_key": "api_key",
                "openai_organization": "org_id",
                "openai_api_base": "api_base",
                "openai_proxy": "https://proxy.com",
            },
        )

```

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/embeddings/test_base_standard.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings import Embeddings`
- `langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests`
- `langchain_openai import OpenAIEmbeddings`

#### Classes

This file defines the following classes:

- `TestOpenAIStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/embeddings/test_base_standard.py](../../../../../../libs/partners/openai/tests/unit_tests/embeddings/test_base_standard.py)
- **Keyword Index**: [test_base_standard.py_kw.md](./test_base_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

