# File Documentation: libs/langchain/tests/unit_tests/callbacks/tracers/test_logging.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/callbacks/tracers/test_logging.py`
- **Filename**: `test_logging.py`
- **Extension**: `.py`
- **Size**: 1,172 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/callbacks/tracers/test_logging.py`.

## Original Source

```py
import logging
import sys
import uuid

import pytest

from langchain_classic.callbacks.tracers import LoggingCallbackHandler


def test_logging(
    caplog: pytest.LogCaptureFixture,
    capsys: pytest.CaptureFixture[str],
) -> None:
    # Set up a Logger and a handler so we can check the Logger's handlers work too
    logger = logging.getLogger("test_logging")
    logger.setLevel(logging.INFO)
    logger.addHandler(logging.StreamHandler(sys.stdout))

    handler = LoggingCallbackHandler(logger, extra={"test": "test_extra"})
    handler.on_text("test", run_id=uuid.uuid4())

    # Assert logging actually took place
    assert len(caplog.record_tuples) == 1
    record = caplog.records[0]
    assert record.name == logger.name
    assert record.levelno == logging.INFO
    assert (
        record.msg == "\x1b[36;1m\x1b[1;3m[text]\x1b[0m \x1b[1mNew text:\x1b[0m\ntest"
    )
    # Check the extra shows up
    assert record.test == "test_extra"  # type: ignore[attr-defined]

    # Assert log handlers worked
    cap_result = capsys.readouterr()
    assert (
        cap_result.out
        == "\x1b[36;1m\x1b[1;3m[text]\x1b[0m \x1b[1mNew text:\x1b[0m\ntest\n"
    )

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/callbacks/tracers/test_logging.py`

This file contains 39 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `logging`
- `sys`
- `uuid`
- `pytest`
- `langchain_classic.callbacks.tracers import LoggingCallbackHandler`

#### Functions

This file defines the following functions:

- `test_logging(
    caplog: pytest.LogCaptureFixture,
    capsys: pytest.CaptureFixture[str],
)`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/callbacks/tracers/test_logging.py](../../../../../../libs/langchain/tests/unit_tests/callbacks/tracers/test_logging.py)
- **Keyword Index**: [test_logging.py_kw.md](./test_logging.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

