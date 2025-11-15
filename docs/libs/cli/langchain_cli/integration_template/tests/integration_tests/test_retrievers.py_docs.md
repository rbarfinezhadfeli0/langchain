# File Documentation: libs/cli/langchain_cli/integration_template/tests/integration_tests/test_retrievers.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_retrievers.py`
- **Filename**: `test_retrievers.py`
- **Extension**: `.py`
- **Size**: 679 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_retrievers.py`.

## Original Source

```py
from typing import Type

from __module_name__.retrievers import __ModuleName__Retriever
from langchain_tests.integration_tests import (
    RetrieversIntegrationTests,
)


class Test__ModuleName__Retriever(RetrieversIntegrationTests):
    @property
    def retriever_constructor(self) -> Type[__ModuleName__Retriever]:
        """Get an empty vectorstore for unit tests."""
        return __ModuleName__Retriever

    @property
    def retriever_constructor_params(self) -> dict:
        return {"k": 2}

    @property
    def retriever_query_example(self) -> str:
        """Returns a str representing the "query" of an example retriever call."""
        return "example query"

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_retrievers.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Type`
- `__module_name__.retrievers import __ModuleName__Retriever`
- `langchain_tests.integration_tests import (`

#### Classes

This file defines the following classes:

- `Test__ModuleName__Retriever`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/integration_template/tests/integration_tests/test_retrievers.py](../../../../../../libs/cli/langchain_cli/integration_template/tests/integration_tests/test_retrievers.py)
- **Keyword Index**: [test_retrievers.py_kw.md](./test_retrievers.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

