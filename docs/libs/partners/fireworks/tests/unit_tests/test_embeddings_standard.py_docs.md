# File Documentation: libs/partners/fireworks/tests/unit_tests/test_embeddings_standard.py

## File Metadata

- **Path**: `libs/partners/fireworks/tests/unit_tests/test_embeddings_standard.py`
- **Filename**: `test_embeddings_standard.py`
- **Extension**: `.py`
- **Size**: 742 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/fireworks/tests/unit_tests/test_embeddings_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests."""

from langchain_core.embeddings import Embeddings
from langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests

from langchain_fireworks import FireworksEmbeddings


class TestFireworksStandard(EmbeddingsUnitTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return FireworksEmbeddings

    @property
    def embeddings_params(self) -> dict:
        return {"api_key": "test_api_key"}

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "FIREWORKS_API_KEY": "api_key",
            },
            {},
            {
                "fireworks_api_key": "api_key",
            },
        )

```

## High-Level Overview

**File**: `libs/partners/fireworks/tests/unit_tests/test_embeddings_standard.py`

This file contains 29 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings import Embeddings`
- `langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests`
- `langchain_fireworks import FireworksEmbeddings`

#### Classes

This file defines the following classes:

- `TestFireworksStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/fireworks/tests/unit_tests/test_embeddings_standard.py](../../../../../libs/partners/fireworks/tests/unit_tests/test_embeddings_standard.py)
- **Keyword Index**: [test_embeddings_standard.py_kw.md](./test_embeddings_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

