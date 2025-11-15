# File Documentation: libs/langchain/tests/integration_tests/chains/openai_functions/test_openapi.py

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/chains/openai_functions/test_openapi.py`
- **Filename**: `test_openapi.py`
- **Extension**: `.py`
- **Size**: 1,490 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/integration_tests/chains/openai_functions/test_openapi.py`.

## Original Source

```py
import json

import pytest

from langchain_classic.chains import OpenAIModerationChain
from langchain_classic.chains.openai_functions.openapi import get_openapi_chain

api_spec = {
    "openapi": "3.0.0",
    "info": {"title": "JSONPlaceholder API", "version": "1.0.0"},
    "servers": [{"url": "https://jsonplaceholder.typicode.com"}],
    "paths": {
        "/posts": {
            "get": {
                "summary": "Get posts",
                "parameters": [
                    {
                        "name": "_limit",
                        "in": "query",
                        "required": False,
                        "schema": {"type": "integer", "example": 2},
                        "description": "Limit the number of results",
                    },
                ],
            },
        },
    },
}


@pytest.mark.requires("openapi_pydantic")
@pytest.mark.requires("langchain_openai")
def test_openai_openapi_chain() -> None:
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    chain = get_openapi_chain(json.dumps(api_spec), llm)
    output = chain.invoke({"query": "Fetch the top two posts."})
    assert len(output["response"]) == 2


@pytest.mark.requires("openai")
def test_openai_moderation_chain_instantiation() -> None:
    """Test OpenAIModerationChain."""
    api_key = "foo"

    moderation = OpenAIModerationChain(openai_api_key=api_key)

    assert isinstance(moderation, OpenAIModerationChain)

```

## High-Level Overview

**File**: `libs/langchain/tests/integration_tests/chains/openai_functions/test_openapi.py`

This file contains 50 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `json`
- `pytest`
- `langchain_classic.chains import OpenAIModerationChain`
- `langchain_classic.chains.openai_functions.openapi import get_openapi_chain`

#### Functions

This file defines the following functions:

- `test_openai_openapi_chain()`
- `test_openai_moderation_chain_instantiation()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/integration_tests/chains/openai_functions/test_openapi.py](../../../../../../libs/langchain/tests/integration_tests/chains/openai_functions/test_openapi.py)
- **Keyword Index**: [test_openapi.py_kw.md](./test_openapi.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

