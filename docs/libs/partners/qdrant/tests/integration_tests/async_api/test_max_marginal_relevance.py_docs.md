# File Documentation: libs/partners/qdrant/tests/integration_tests/async_api/test_max_marginal_relevance.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/async_api/test_max_marginal_relevance.py`
- **Filename**: `test_max_marginal_relevance.py`
- **Extension**: `.py`
- **Size**: 1,753 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/tests/integration_tests/async_api/test_max_marginal_relevance.py`.

## Original Source

```py
from __future__ import annotations

import pytest  # type: ignore[import-not-found]
from langchain_core.documents import Document

from langchain_qdrant import Qdrant
from tests.integration_tests.common import (
    ConsistentFakeEmbeddings,
    assert_documents_equals,
)
from tests.integration_tests.fixtures import (
    qdrant_locations,
)


@pytest.mark.parametrize("batch_size", [1, 64])
@pytest.mark.parametrize("content_payload_key", [Qdrant.CONTENT_KEY, "test_content"])
@pytest.mark.parametrize("metadata_payload_key", [Qdrant.METADATA_KEY, "test_metadata"])
@pytest.mark.parametrize("vector_name", [None, "my-vector"])
@pytest.mark.parametrize("qdrant_location", qdrant_locations())
async def test_qdrant_max_marginal_relevance_search(
    batch_size: int,
    content_payload_key: str,
    metadata_payload_key: str,
    vector_name: str | None,
    qdrant_location: str,
) -> None:
    """Test end to end construction and MRR search."""
    texts = ["foo", "bar", "baz"]
    metadatas = [{"page": i} for i in range(len(texts))]
    docsearch = Qdrant.from_texts(
        texts,
        ConsistentFakeEmbeddings(),
        metadatas=metadatas,
        content_payload_key=content_payload_key,
        metadata_payload_key=metadata_payload_key,
        batch_size=batch_size,
        vector_name=vector_name,
        location=qdrant_location,
        distance_func="EUCLID",  # Euclid distance used to avoid normalization
    )
    output = await docsearch.amax_marginal_relevance_search(
        "foo", k=2, fetch_k=3, lambda_mult=0.0
    )
    assert_documents_equals(
        output,
        [
            Document(page_content="foo", metadata={"page": 0}),
            Document(page_content="baz", metadata={"page": 2}),
        ],
    )

```

## High-Level Overview

**File**: `libs/partners/qdrant/tests/integration_tests/async_api/test_max_marginal_relevance.py`

This file contains 52 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `pytest  # type: ignore[import-not-found]`
- `langchain_core.documents import Document`
- `langchain_qdrant import Qdrant`
- `tests.integration_tests.common import (`
- `tests.integration_tests.fixtures import (`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/qdrant/tests/integration_tests/async_api/test_max_marginal_relevance.py](../../../../../../libs/partners/qdrant/tests/integration_tests/async_api/test_max_marginal_relevance.py)
- **Keyword Index**: [test_max_marginal_relevance.py_kw.md](./test_max_marginal_relevance.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

