# File Documentation: libs/langchain/langchain_classic/chains/openai_functions/utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/openai_functions/utils.py`
- **Filename**: `utils.py`
- **Extension**: `.py`
- **Size**: 1,239 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/openai_functions/utils.py`.

## Original Source

```py
from typing import Any


def _resolve_schema_references(schema: Any, definitions: dict[str, Any]) -> Any:
    """Resolve the $ref keys in a JSON schema object using the provided definitions."""
    if isinstance(schema, list):
        for i, item in enumerate(schema):
            schema[i] = _resolve_schema_references(item, definitions)
    elif isinstance(schema, dict):
        if "$ref" in schema:
            ref_key = schema.pop("$ref").split("/")[-1]
            ref = definitions.get(ref_key, {})
            schema.update(ref)
        else:
            for key, value in schema.items():
                schema[key] = _resolve_schema_references(value, definitions)
    return schema


def _convert_schema(schema: dict) -> dict:
    props = {k: {"title": k, **v} for k, v in schema["properties"].items()}
    return {
        "type": "object",
        "properties": props,
        "required": schema.get("required", []),
    }


def get_llm_kwargs(function: dict) -> dict:
    """Return the kwargs for the LLMChain constructor.

    Args:
        function: The function to use.

    Returns:
        The kwargs for the LLMChain constructor.
    """
    return {"functions": [function], "function_call": {"name": function["name"]}}

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/openai_functions/utils.py`

This file contains 39 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`

#### Functions

This file defines the following functions:

- `_resolve_schema_references(schema: Any, definitions: dict[str, Any])`
- `_convert_schema(schema: dict)`
- `get_llm_kwargs(function: dict)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/openai_functions/utils.py](../../../../../libs/langchain/langchain_classic/chains/openai_functions/utils.py)
- **Keyword Index**: [utils.py_kw.md](./utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

