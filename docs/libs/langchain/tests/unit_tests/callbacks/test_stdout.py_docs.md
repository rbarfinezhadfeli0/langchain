# File Documentation: libs/langchain/tests/unit_tests/callbacks/test_stdout.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/callbacks/test_stdout.py`
- **Filename**: `test_stdout.py`
- **Extension**: `.py`
- **Size**: 1,336 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/callbacks/test_stdout.py`.

## Original Source

```py
from typing import Any

import pytest
from langchain_core.callbacks import CallbackManagerForChainRun
from typing_extensions import override

from langchain_classic.callbacks import StdOutCallbackHandler
from langchain_classic.chains.base import Chain


class FakeChain(Chain):
    """Fake chain class for testing purposes."""

    be_correct: bool = True
    the_input_keys: list[str] = ["foo"]
    the_output_keys: list[str] = ["bar"]

    @property
    def input_keys(self) -> list[str]:
        """Input keys."""
        return self.the_input_keys

    @property
    def output_keys(self) -> list[str]:
        """Output key of bar."""
        return self.the_output_keys

    @override
    def _call(
        self,
        inputs: dict[str, str],
        run_manager: CallbackManagerForChainRun | None = None,
    ) -> dict[str, str]:
        return {"bar": "bar"}


def test_stdoutcallback(capsys: pytest.CaptureFixture) -> Any:
    """Test the stdout callback handler."""
    chain_test = FakeChain(callbacks=[StdOutCallbackHandler(color="red")])
    chain_test.invoke({"foo": "bar"})
    # Capture the output
    captured = capsys.readouterr()
    # Assert the output is as expected
    assert captured.out == (
        "\n\n\x1b[1m> Entering new FakeChain "
        "chain...\x1b[0m\n\n\x1b[1m> Finished chain.\x1b[0m\n"
    )

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/callbacks/test_stdout.py`

This file contains 48 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `pytest`
- `langchain_core.callbacks import CallbackManagerForChainRun`
- `typing_extensions import override`
- `langchain_classic.callbacks import StdOutCallbackHandler`
- `langchain_classic.chains.base import Chain`

#### Classes

This file defines the following classes:

- `FakeChain`

#### Functions

This file defines the following functions:

- `test_stdoutcallback(capsys: pytest.CaptureFixture)`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/callbacks/test_stdout.py](../../../../../libs/langchain/tests/unit_tests/callbacks/test_stdout.py)
- **Keyword Index**: [test_stdout.py_kw.md](./test_stdout.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

