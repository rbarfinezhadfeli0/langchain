# Documentation: document_loaders.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/integration_template/document_loaders.py`
- **Type**: .py
- **Size**: 2112 bytes
- **Lines**: 75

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

## Overview

This is a Python source file: `document_loaders.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

__ModuleName__ document loader.

## Detailed Analysis

### Classes

#### `__ModuleName__Loader`
- Inherits from: `BaseLoader`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_document_loaders.py` or `libs_cli_langchain_cli_integration_template_integration_template_document_loaders_test.py`
