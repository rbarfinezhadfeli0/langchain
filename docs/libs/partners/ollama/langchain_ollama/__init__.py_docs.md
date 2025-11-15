# File Documentation: libs/partners/ollama/langchain_ollama/__init__.py

## File Metadata

- **Path**: `libs/partners/ollama/langchain_ollama/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,283 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/ollama/langchain_ollama/__init__.py`.

## Original Source

```py
"""This is the langchain_ollama package.

Provides infrastructure for interacting with the [Ollama](https://ollama.com/)
service.

!!! note
    **Newly added in 0.3.4:** `validate_model_on_init` param on all models.
    This parameter allows you to validate the model exists in Ollama locally on
    initialization. If set to `True`, it will raise an error if the model does not
    exist locally. This is useful for ensuring that the model is available before
    attempting to use it, especially in environments where models may not be
    pre-downloaded.

"""

from importlib import metadata
from importlib.metadata import PackageNotFoundError

from langchain_ollama.chat_models import ChatOllama
from langchain_ollama.embeddings import OllamaEmbeddings
from langchain_ollama.llms import OllamaLLM


def _raise_package_not_found_error() -> None:
    raise PackageNotFoundError


try:
    if __package__ is None:
        _raise_package_not_found_error()
    __version__ = metadata.version(__package__)
except metadata.PackageNotFoundError:
    # Case where package metadata is not available.
    __version__ = ""
del metadata  # optional, avoids polluting the results of dir(__package__)

__all__ = [
    "ChatOllama",
    "OllamaEmbeddings",
    "OllamaLLM",
    "__version__",
]

```

## High-Level Overview

**File**: `libs/partners/ollama/langchain_ollama/__init__.py`

This file contains 43 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib import metadata`
- `importlib.metadata import PackageNotFoundError`
- `langchain_ollama.chat_models import ChatOllama`
- `langchain_ollama.embeddings import OllamaEmbeddings`
- `langchain_ollama.llms import OllamaLLM`

#### Functions

This file defines the following functions:

- `_raise_package_not_found_error()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/ollama/langchain_ollama/__init__.py](../../../../libs/partners/ollama/langchain_ollama/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

