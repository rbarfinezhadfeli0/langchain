# File Documentation: libs/cli/langchain_cli/integration_template/integration_template/__init__.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/integration_template/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 942 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/integration_template/integration_template/__init__.py`.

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

## High-Level Overview

**File**: `libs/cli/langchain_cli/integration_template/integration_template/__init__.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib import metadata`
- `__module_name__.chat_models import Chat__ModuleName__`
- `__module_name__.document_loaders import __ModuleName__Loader`
- `__module_name__.embeddings import __ModuleName__Embeddings`
- `__module_name__.retrievers import __ModuleName__Retriever`
- `__module_name__.toolkits import __ModuleName__Toolkit`
- `__module_name__.tools import __ModuleName__Tool`
- `__module_name__.vectorstores import __ModuleName__VectorStore`

## Related Files

- **Source**: [libs/cli/langchain_cli/integration_template/integration_template/__init__.py](../../../../../libs/cli/langchain_cli/integration_template/integration_template/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

