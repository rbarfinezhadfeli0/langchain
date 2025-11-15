# Documentation: conftest.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/conftest.py`
- **Type**: .py
- **Size**: 489 bytes
- **Lines**: 16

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

## Overview

This is a Python source file: `conftest.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Clean up all collections after the each test.

## Detailed Analysis

### Functions

#### `pytest_runtest_teardown()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
