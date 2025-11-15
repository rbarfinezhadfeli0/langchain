# Documentation: test_embeddings.py

## File Metadata

- **Path**: `libs/partners/mistralai/tests/unit_tests/test_embeddings.py`
- **Type**: .py
- **Size**: 546 bytes
- **Lines**: 18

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

## Overview

This is a Python source file: `test_embeddings.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_mistral_init()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
