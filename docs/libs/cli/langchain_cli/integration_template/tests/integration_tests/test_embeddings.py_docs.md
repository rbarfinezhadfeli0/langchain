# File Documentation: libs/cli/langchain_cli/integration_template/tests/integration_tests/test_embeddings.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_embeddings.py`
- **Filename**: `test_embeddings.py`
- **Extension**: `.py`
- **Size**: 498 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_embeddings.py`.

## Original Source

```py
"""Test __ModuleName__ embeddings."""

from typing import Type

from __module_name__.embeddings import __ModuleName__Embeddings
from langchain_tests.integration_tests import EmbeddingsIntegrationTests


class TestParrotLinkEmbeddingsIntegration(EmbeddingsIntegrationTests):
    @property
    def embeddings_class(self) -> Type[__ModuleName__Embeddings]:
        return __ModuleName__Embeddings

    @property
    def embedding_model_params(self) -> dict:
        return {"model": "nest-embed-001"}

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_embeddings.py`

This file contains 17 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Type`
- `__module_name__.embeddings import __ModuleName__Embeddings`
- `langchain_tests.integration_tests import EmbeddingsIntegrationTests`

#### Classes

This file defines the following classes:

- `TestParrotLinkEmbeddingsIntegration`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/integration_template/tests/integration_tests/test_embeddings.py](../../../../../../libs/cli/langchain_cli/integration_template/tests/integration_tests/test_embeddings.py)
- **Keyword Index**: [test_embeddings.py_kw.md](./test_embeddings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

