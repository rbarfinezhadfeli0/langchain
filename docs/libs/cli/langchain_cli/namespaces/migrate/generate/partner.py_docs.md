# File Documentation: libs/cli/langchain_cli/namespaces/migrate/generate/partner.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/generate/partner.py`
- **Filename**: `partner.py`
- **Extension**: `.py`
- **Size**: 1,520 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/namespaces/migrate/generate/partner.py`.

## Original Source

```py
"""Generate migrations for partner packages."""

import importlib

from langchain_core.documents import BaseDocumentCompressor, BaseDocumentTransformer
from langchain_core.embeddings import Embeddings
from langchain_core.language_models import BaseLanguageModel
from langchain_core.retrievers import BaseRetriever
from langchain_core.vectorstores import VectorStore

from langchain_cli.namespaces.migrate.generate.utils import (
    COMMUNITY_PKG,
    find_subclasses_in_module,
    list_classes_by_package,
    list_init_imports_by_package,
)

# PUBLIC API


def get_migrations_for_partner_package(pkg_name: str) -> list[tuple[str, str]]:
    """Generate migrations from community package to partner package.

    This code works

    Args:
        pkg_name: The name of the partner package.

    Returns:
        List of 2-tuples containing old and new import paths.
    """
    package = importlib.import_module(pkg_name)
    classes_ = find_subclasses_in_module(
        package,
        [
            BaseLanguageModel,
            Embeddings,
            BaseRetriever,
            VectorStore,
            BaseDocumentTransformer,
            BaseDocumentCompressor,
        ],
    )
    community_classes = list_classes_by_package(str(COMMUNITY_PKG))
    imports_for_pkg = list_init_imports_by_package(str(COMMUNITY_PKG))

    old_paths = community_classes + imports_for_pkg

    return [
        (f"{module}.{item}", f"{pkg_name}.{item}")
        for module, item in old_paths
        if item in classes_
    ]

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/namespaces/migrate/generate/partner.py`

This file contains 54 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib`
- `langchain_core.documents import BaseDocumentCompressor, BaseDocumentTransformer`
- `langchain_core.embeddings import Embeddings`
- `langchain_core.language_models import BaseLanguageModel`
- `langchain_core.retrievers import BaseRetriever`
- `langchain_core.vectorstores import VectorStore`
- `langchain_cli.namespaces.migrate.generate.utils import (`

#### Functions

This file defines the following functions:

- `get_migrations_for_partner_package(pkg_name: str)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/namespaces/migrate/generate/partner.py](../../../../../../libs/cli/langchain_cli/namespaces/migrate/generate/partner.py)
- **Keyword Index**: [partner.py_kw.md](./partner.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

