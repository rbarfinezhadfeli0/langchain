# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/ollama/langchain_ollama/__init__.py`
- **Type**: .py
- **Size**: 1283 bytes
- **Lines**: 43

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

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

This is the langchain_ollama package.

Provides infrastructure for interacting with the [Ollama](https://ollama.com/)
service.

!!! note
    **Newly added in 0.3.4:** `validate_model_on_init` param on all models.
    This parameter allows you to validate the model exists in Ollama locally on
    initialization. If set to `True`, it will raise an error if the model does not
    exist locally. This is useful for ensuring that the model is available before
    attempting to use it, especially in environments where models may not be
    pre-downloaded.

## Detailed Analysis

### Functions

#### `_raise_package_not_found_error()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_ollama_langchain_ollama___init___test.py`
