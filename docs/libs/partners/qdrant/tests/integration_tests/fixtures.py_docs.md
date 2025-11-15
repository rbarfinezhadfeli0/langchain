# File Documentation: libs/partners/qdrant/tests/integration_tests/fixtures.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/fixtures.py`
- **Filename**: `fixtures.py`
- **Extension**: `.py`
- **Size**: 1,084 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/tests/integration_tests/fixtures.py`.

## Original Source

```py
import logging
import os

from langchain_qdrant.qdrant import RetrievalMode
from tests.integration_tests.common import qdrant_running_locally

logger = logging.getLogger(__name__)


def qdrant_locations(use_in_memory: bool = True) -> list[str]:  # noqa: FBT001, FBT002
    locations = []

    if use_in_memory:
        logger.info("Running Qdrant tests with in-memory mode.")
        locations.append(":memory:")

    if qdrant_running_locally():
        logger.info("Running Qdrant tests with local Qdrant instance.")
        locations.append("http://localhost:6333")

    if qdrant_url := os.getenv("QDRANT_URL"):
        logger.info("Running Qdrant tests with Qdrant instance at %s.", qdrant_url)
        locations.append(qdrant_url)

    return locations


def retrieval_modes(
    *, dense: bool = True, sparse: bool = True, hybrid: bool = True
) -> list[RetrievalMode]:
    modes = []

    if dense:
        modes.append(RetrievalMode.DENSE)

    if sparse:
        modes.append(RetrievalMode.SPARSE)

    if hybrid:
        modes.append(RetrievalMode.HYBRID)

    return modes

```

## High-Level Overview

**File**: `libs/partners/qdrant/tests/integration_tests/fixtures.py`

This file contains 43 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `logging`
- `os`
- `langchain_qdrant.qdrant import RetrievalMode`
- `tests.integration_tests.common import qdrant_running_locally`

#### Functions

This file defines the following functions:

- `qdrant_locations(use_in_memory: bool = True)`
- `retrieval_modes(
    *, dense: bool = True, sparse: bool = True, hybrid: bool = True
)`

## Related Files

- **Source**: [libs/partners/qdrant/tests/integration_tests/fixtures.py](../../../../../libs/partners/qdrant/tests/integration_tests/fixtures.py)
- **Keyword Index**: [fixtures.py_kw.md](./fixtures.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

