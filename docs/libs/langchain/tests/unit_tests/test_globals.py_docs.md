# File Documentation: libs/langchain/tests/unit_tests/test_globals.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/test_globals.py`
- **Filename**: `test_globals.py`
- **Extension**: `.py`
- **Size**: 2,762 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/test_globals.py`.

## Original Source

```py
import warnings

from langchain_core.globals import get_debug as core_get_debug
from langchain_core.globals import get_verbose as core_get_verbose
from langchain_core.globals import set_debug as core_set_debug
from langchain_core.globals import set_verbose as core_set_verbose

from langchain_classic.globals import get_debug, get_verbose, set_debug, set_verbose


def test_no_warning() -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error")

        get_debug()
        set_debug(False)
        get_verbose()
        set_verbose(False)
        core_get_debug()
        core_set_debug(value=False)
        core_get_verbose()
        core_set_verbose(value=False)


def test_debug_is_settable_via_setter() -> None:
    from langchain_core import globals as langchain_globals
    from langchain_core.callbacks.manager import _get_debug

    previous_value = langchain_globals._debug
    previous_fn_reading = _get_debug()
    assert previous_value == previous_fn_reading

    # Flip the value of the flag.
    set_debug(not previous_value)

    new_value = langchain_globals._debug
    new_fn_reading = _get_debug()

    try:
        # We successfully changed the value of `debug`.
        assert new_value != previous_value

        # If we access `debug` via a function used elsewhere in langchain,
        # it also sees the same new value.
        assert new_value == new_fn_reading

        # If we access `debug` via `get_debug()` we also get the same value.
        assert new_value == get_debug()
    finally:
        # Make sure we don't alter global state, even if the test fails.
        # Always reset `debug` to the value it had before.
        set_debug(previous_value)


def test_verbose_is_settable_via_setter() -> None:
    from langchain_core import globals as langchain_globals

    from langchain_classic.chains.base import _get_verbosity

    previous_value = langchain_globals._verbose
    previous_fn_reading = _get_verbosity()
    assert previous_value == previous_fn_reading

    # Flip the value of the flag.
    set_verbose(not previous_value)

    new_value = langchain_globals._verbose
    new_fn_reading = _get_verbosity()

    try:
        # We successfully changed the value of `verbose`.
        assert new_value != previous_value

        # If we access `verbose` via a function used elsewhere in langchain,
        # it also sees the same new value.
        assert new_value == new_fn_reading

        # If we access `verbose` via `get_verbose()` we also get the same value.
        assert new_value == get_verbose()
    finally:
        # Make sure we don't alter global state, even if the test fails.
        # Always reset `verbose` to the value it had before.
        set_verbose(previous_value)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/test_globals.py`

This file contains 84 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `warnings`
- `langchain_core.globals import get_debug as core_get_debug`
- `langchain_core.globals import get_verbose as core_get_verbose`
- `langchain_core.globals import set_debug as core_set_debug`
- `langchain_core.globals import set_verbose as core_set_verbose`
- `langchain_classic.globals import get_debug, get_verbose, set_debug, set_verbose`

#### Functions

This file defines the following functions:

- `test_no_warning()`
- `test_debug_is_settable_via_setter()`
- `test_verbose_is_settable_via_setter()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/test_globals.py](../../../../libs/langchain/tests/unit_tests/test_globals.py)
- **Keyword Index**: [test_globals.py_kw.md](./test_globals.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

