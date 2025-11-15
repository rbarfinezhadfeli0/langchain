# File Documentation: libs/partners/mistralai/tests/unit_tests/test_embeddings.py

## File Metadata

- **Path**: `libs/partners/mistralai/tests/unit_tests/test_embeddings.py`
- **Filename**: `test_embeddings.py`
- **Extension**: `.py`
- **Size**: 546 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/mistralai/tests/unit_tests/test_embeddings.py`.

## Original Source

```py
import os
from typing import cast

from pydantic import SecretStr

from langchain_mistralai import MistralAIEmbeddings

os.environ["MISTRAL_API_KEY"] = "foo"


def test_mistral_init() -> None:
    for model in [
        MistralAIEmbeddings(model="mistral-embed", mistral_api_key="test"),  # type: ignore[call-arg]
        MistralAIEmbeddings(model="mistral-embed", api_key="test"),  # type: ignore[arg-type]
    ]:
        assert model.model == "mistral-embed"
        assert cast("SecretStr", model.mistral_api_key).get_secret_value() == "test"

```

## High-Level Overview

**File**: `libs/partners/mistralai/tests/unit_tests/test_embeddings.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `typing import cast`
- `pydantic import SecretStr`
- `langchain_mistralai import MistralAIEmbeddings`

#### Functions

This file defines the following functions:

- `test_mistral_init()`

## Related Files

- **Source**: [libs/partners/mistralai/tests/unit_tests/test_embeddings.py](../../../../../libs/partners/mistralai/tests/unit_tests/test_embeddings.py)
- **Keyword Index**: [test_embeddings.py_kw.md](./test_embeddings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

