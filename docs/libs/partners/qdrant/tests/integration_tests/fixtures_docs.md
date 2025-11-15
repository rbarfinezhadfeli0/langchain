# Documentation: fixtures.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/fixtures.py`
- **Type**: .py
- **Size**: 1084 bytes
- **Lines**: 43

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

## Overview

This is a Python source file: `fixtures.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `qdrant_locations(use_in_memory: bool = True)`
- Returns: `list[str]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_fixtures.py` or `libs_partners_qdrant_tests_integration_tests_fixtures_test.py`
