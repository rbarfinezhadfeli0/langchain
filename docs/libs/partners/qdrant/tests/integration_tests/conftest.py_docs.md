# File Documentation: libs/partners/qdrant/tests/integration_tests/conftest.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/conftest.py`
- **Filename**: `conftest.py`
- **Extension**: `.py`
- **Size**: 489 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/tests/integration_tests/conftest.py`.

## Original Source

```py
import os

from qdrant_client import QdrantClient

from tests.integration_tests.fixtures import qdrant_locations


def pytest_runtest_teardown() -> None:
    """Clean up all collections after the each test."""
    for location in qdrant_locations():
        client = QdrantClient(location=location, api_key=os.getenv("QDRANT_API_KEY"))
        collections = client.get_collections().collections

        for collection in collections:
            client.delete_collection(collection.name)

```

## High-Level Overview

**File**: `libs/partners/qdrant/tests/integration_tests/conftest.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `qdrant_client import QdrantClient`
- `tests.integration_tests.fixtures import qdrant_locations`

#### Functions

This file defines the following functions:

- `pytest_runtest_teardown()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/qdrant/tests/integration_tests/conftest.py](../../../../../libs/partners/qdrant/tests/integration_tests/conftest.py)
- **Keyword Index**: [conftest.py_kw.md](./conftest.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

