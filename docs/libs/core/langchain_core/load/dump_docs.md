# Documentation: dump.py

## File Metadata

- **Path**: `libs/core/langchain_core/load/dump.py`
- **Type**: .py
- **Size**: 2616 bytes
- **Lines**: 83

## Original Source

```py
"""Dump objects to json."""

import json
from typing import Any

from pydantic import BaseModel

from langchain_core.load.serializable import Serializable, to_json_not_implemented
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration


def default(obj: Any) -> Any:
    """Return a default value for an object.

    Args:
        obj: The object to serialize to json if it is a Serializable object.

    Returns:
        A JSON serializable object or a SerializedNotImplemented object.
    """
    if isinstance(obj, Serializable):
        return obj.to_json()
    return to_json_not_implemented(obj)


def _dump_pydantic_models(obj: Any) -> Any:
    if (
        isinstance(obj, ChatGeneration)
        and isinstance(obj.message, AIMessage)
        and (parsed := obj.message.additional_kwargs.get("parsed"))
        and isinstance(parsed, BaseModel)
    ):
        obj_copy = obj.model_copy(deep=True)
        obj_copy.message.additional_kwargs["parsed"] = parsed.model_dump()
        return obj_copy
    return obj


def dumps(obj: Any, *, pretty: bool = False, **kwargs: Any) -> str:
    """Return a JSON string representation of an object.

    Args:
        obj: The object to dump.
        pretty: Whether to pretty print the json. If `True`, the json will be
            indented with 2 spaces (if no indent is provided as part of `kwargs`).
        **kwargs: Additional arguments to pass to `json.dumps`

    Returns:
        A JSON string representation of the object.

    Raises:
        ValueError: If `default` is passed as a kwarg.
    """
    if "default" in kwargs:
        msg = "`default` should not be passed to dumps"
        raise ValueError(msg)
    try:
        obj = _dump_pydantic_models(obj)
        if pretty:
            indent = kwargs.pop("indent", 2)
            return json.dumps(obj, default=default, indent=indent, **kwargs)
        return json.dumps(obj, default=default, **kwargs)
    except TypeError:
        if pretty:
            indent = kwargs.pop("indent", 2)
            return json.dumps(to_json_not_implemented(obj), indent=indent, **kwargs)
        return json.dumps(to_json_not_implemented(obj), **kwargs)


def dumpd(obj: Any) -> Any:
    """Return a dict representation of an object.

    Args:
        obj: The object to dump.

    Returns:
        Dictionary that can be serialized to json using `json.dumps`.
    """
    # Unfortunately this function is not as efficient as it could be because it first
    # dumps the object to a json string and then loads it back into a dictionary.
    return json.loads(dumps(obj))

```

## Overview

This is a Python source file: `dump.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Dump objects to json.

## Detailed Analysis

### Functions

#### `default(obj: Any)`
- Returns: `Any`

#### `_dump_pydantic_models(obj: Any)`
- Returns: `Any`

#### `dumps(obj: Any, *, pretty: bool = False, **kwargs: Any)`
- Returns: `str`

#### `dumpd(obj: Any)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_dump.py` or `libs_core_langchain_core_load_dump_test.py`
