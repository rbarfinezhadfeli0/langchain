# File Documentation: libs/langchain/tests/unit_tests/utils/test_openai_functions.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/utils/test_openai_functions.py`
- **Filename**: `test_openai_functions.py`
- **Extension**: `.py`
- **Size**: 2,212 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/utils/test_openai_functions.py`.

## Original Source

```py
from langchain_core.utils.function_calling import convert_to_openai_function
from pydantic import BaseModel, Field


def test_convert_pydantic_to_openai_function() -> None:
    class Data(BaseModel):
        """The data to return."""

        key: str = Field(..., description="API key")
        days: int = Field(default=0, description="Number of days to forecast")

    actual = convert_to_openai_function(Data)
    expected = {
        "name": "Data",
        "description": "The data to return.",
        "parameters": {
            "type": "object",
            "properties": {
                "key": {"description": "API key", "type": "string"},
                "days": {
                    "description": "Number of days to forecast",
                    "default": 0,
                    "type": "integer",
                },
            },
            "required": ["key"],
        },
    }
    assert actual == expected


def test_convert_pydantic_to_openai_function_nested() -> None:
    class Data(BaseModel):
        """The data to return."""

        key: str = Field(..., description="API key")
        days: int = Field(default=0, description="Number of days to forecast")

    class Model(BaseModel):
        """The model to return."""

        data: Data

    actual = convert_to_openai_function(Model)
    expected = {
        "name": "Model",
        "description": "The model to return.",
        "parameters": {
            "type": "object",
            "properties": {
                "data": {
                    "description": "The data to return.",
                    "type": "object",
                    "properties": {
                        "key": {
                            "description": "API key",
                            "type": "string",
                        },
                        "days": {
                            "description": "Number of days to forecast",
                            "default": 0,
                            "type": "integer",
                        },
                    },
                    "required": ["key"],
                },
            },
            "required": ["data"],
        },
    }
    assert actual == expected

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/utils/test_openai_functions.py`

This file contains 72 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.utils.function_calling import convert_to_openai_function`
- `pydantic import BaseModel, Field`

#### Functions

This file defines the following functions:

- `test_convert_pydantic_to_openai_function()`
- `test_convert_pydantic_to_openai_function_nested()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/utils/test_openai_functions.py](../../../../../libs/langchain/tests/unit_tests/utils/test_openai_functions.py)
- **Keyword Index**: [test_openai_functions.py_kw.md](./test_openai_functions.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

