# Documentation: _api.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/indexes/_api.py`
- **Type**: .py
- **Size**: 252 bytes
- **Lines**: 6

## Original Source

```py
from langchain_core.indexing.api import _abatch, _batch, _HashedDocument

# Please do not use these in your application. These are private APIs.
# Here to avoid changing unit tests during a migration.
__all__ = ["_HashedDocument", "_abatch", "_batch"]

```

## Overview

This is a Python source file: `_api.py`

- Imports external modules

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test__api.py` or `libs_langchain_langchain_classic_indexes__api_test.py`
