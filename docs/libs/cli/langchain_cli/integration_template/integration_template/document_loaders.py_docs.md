# File Documentation: libs/cli/langchain_cli/integration_template/integration_template/document_loaders.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/integration_template/document_loaders.py`
- **Filename**: `document_loaders.py`
- **Extension**: `.py`
- **Size**: 2,112 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/integration_template/integration_template/document_loaders.py`.

## Original Source

```py
"""__ModuleName__ document loader."""

from typing import Iterator

from langchain_core.document_loaders.base import BaseLoader
from langchain_core.documents import Document


class __ModuleName__Loader(BaseLoader):
    # TODO: Replace all TODOs in docstring. See example docstring:
    # https://github.com/langchain-ai/langchain/blob/869523ad728e6b76d77f170cce13925b4ebc3c1e/libs/community/langchain_community/document_loaders/recursive_url_loader.py#L54
    """
    __ModuleName__ document loader integration

    # TODO: Replace with relevant packages, env vars.
    Setup:
        Install `__package_name__` and set environment variable
        `__MODULE_NAME___API_KEY`.

        ```bash
        pip install -U __package_name__
        export __MODULE_NAME___API_KEY="your-api-key"
        ```

    # TODO: Replace with relevant init params.
    Instantiate:
        ```python
        from langchain_community.document_loaders import __ModuleName__Loader

        loader = __ModuleName__Loader(
            # required params = ...
            # other params = ...
        )
        ```

    Lazy load:
        ```python
        docs = []
        docs_lazy = loader.lazy_load()

        # async variant:
        # docs_lazy = await loader.alazy_load()

        for doc in docs_lazy:
            docs.append(doc)
        print(docs[0].page_content[:100])
        print(docs[0].metadata)
        ```

        ```python
        TODO: Example output
        ```

    # TODO: Delete if async load is not implemented
    Async load:
        ```python
        docs = await loader.aload()
        print(docs[0].page_content[:100])
        print(docs[0].metadata)
        ```

        ```python
        TODO: Example output

        ```
    """

    # TODO: This method must be implemented to load documents.
    # Do not implement load(), a default implementation is already available.
    def lazy_load(self) -> Iterator[Document]:
        raise NotImplementedError()

    # TODO: Implement if you would like to change default BaseLoader implementation
    # async def alazy_load(self) -> AsyncIterator[Document]:

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/integration_template/integration_template/document_loaders.py`

This file contains 75 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Iterator`
- `langchain_core.document_loaders.base import BaseLoader`
- `langchain_core.documents import Document`

#### Classes

This file defines the following classes:

- `__ModuleName__Loader`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/integration_template/integration_template/document_loaders.py](../../../../../libs/cli/langchain_cli/integration_template/integration_template/document_loaders.py)
- **Keyword Index**: [document_loaders.py_kw.md](./document_loaders.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

