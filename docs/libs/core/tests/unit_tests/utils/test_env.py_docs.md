# File Documentation: libs/core/tests/unit_tests/utils/test_env.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/utils/test_env.py`
- **Filename**: `test_env.py`
- **Extension**: `.py`
- **Size**: 1,445 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/utils/test_env.py`.

## Original Source

```py
import pytest

from langchain_core.utils.env import get_from_dict_or_env


def test_get_from_dict_or_env() -> None:
    assert (
        get_from_dict_or_env(
            {
                "a": "foo",
            },
            ["a"],
            "__SOME_KEY_IN_ENV",
        )
        == "foo"
    )

    assert (
        get_from_dict_or_env(
            {
                "a": "foo",
            },
            ["b", "a"],
            "__SOME_KEY_IN_ENV",
        )
        == "foo"
    )

    assert (
        get_from_dict_or_env(
            {
                "a": "foo",
            },
            "a",
            "__SOME_KEY_IN_ENV",
        )
        == "foo"
    )

    assert (
        get_from_dict_or_env(
            {
                "a": "foo",
            },
            "not exists",
            "__SOME_KEY_IN_ENV",
            default="default",
        )
        == "default"
    )

    # Not the most obvious behavior, but
    # this is how it works right now
    with pytest.raises(
        ValueError,
        match="Did not find not exists, "
        "please add an environment variable `__SOME_KEY_IN_ENV` which contains it, "
        "or pass `not exists` as a named parameter",
    ):
        assert (
            get_from_dict_or_env(
                {
                    "a": "foo",
                },
                "not exists",
                "__SOME_KEY_IN_ENV",
            )
            is None
        )

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/utils/test_env.py`

This file contains 70 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.utils.env import get_from_dict_or_env`

#### Functions

This file defines the following functions:

- `test_get_from_dict_or_env()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/utils/test_env.py](../../../../../libs/core/tests/unit_tests/utils/test_env.py)
- **Keyword Index**: [test_env.py_kw.md](./test_env.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

