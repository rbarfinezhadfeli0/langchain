# Documentation: __init__.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/integration_template/__init__.py`
- **Type**: .py
- **Size**: 942 bytes
- **Lines**: 28

## Original Source

```py
from importlib import metadata

from __module_name__.chat_models import Chat__ModuleName__
from __module_name__.document_loaders import __ModuleName__Loader
from __module_name__.embeddings import __ModuleName__Embeddings
from __module_name__.retrievers import __ModuleName__Retriever
from __module_name__.toolkits import __ModuleName__Toolkit
from __module_name__.tools import __ModuleName__Tool
from __module_name__.vectorstores import __ModuleName__VectorStore

try:
    __version__ = metadata.version(__package__)
except metadata.PackageNotFoundError:
    # Case where package metadata is not available.
    __version__ = ""
del metadata  # optional, avoids polluting the results of dir(__package__)

__all__ = [
    "Chat__ModuleName__",
    "__ModuleName__VectorStore",
    "__ModuleName__Embeddings",
    "__ModuleName__Loader",
    "__ModuleName__Retriever",
    "__ModuleName__Toolkit",
    "__ModuleName__Tool",
    "__version__",
]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_cli_langchain_cli_integration_template_integration_template___init___test.py`
