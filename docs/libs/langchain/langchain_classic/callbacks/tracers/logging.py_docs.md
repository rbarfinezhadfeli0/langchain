# File Documentation: libs/langchain/langchain_classic/callbacks/tracers/logging.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/callbacks/tracers/logging.py`
- **Filename**: `logging.py`
- **Extension**: `.py`
- **Size**: 1,694 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/callbacks/tracers/logging.py`.

## Original Source

```py
__all__ = ["LoggingCallbackHandler"]

import logging
from typing import Any
from uuid import UUID

from langchain_core.exceptions import TracerException
from langchain_core.tracers.stdout import FunctionCallbackHandler
from langchain_core.utils.input import get_bolded_text, get_colored_text
from typing_extensions import override


class LoggingCallbackHandler(FunctionCallbackHandler):
    """Tracer that logs via the input Logger."""

    name: str = "logging_callback_handler"

    def __init__(
        self,
        logger: logging.Logger,
        log_level: int = logging.INFO,
        extra: dict | None = None,
        **kwargs: Any,
    ) -> None:
        """Initialize the LoggingCallbackHandler.

        Args:
            logger: the logger to use for logging
            log_level: the logging level (default: logging.INFO)
            extra: the extra context to log (default: None)
            **kwargs: additional keyword arguments.
        """
        log_method = getattr(logger, logging.getLevelName(level=log_level).lower())

        def callback(text: str) -> None:
            log_method(text, extra=extra)

        super().__init__(function=callback, **kwargs)

    @override
    def on_text(
        self,
        text: str,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> None:
        try:
            crumbs_str = f"[{self.get_breadcrumbs(run=self._get_run(run_id=run_id))}] "
        except TracerException:
            crumbs_str = ""
        self.function_callback(
            f"{get_colored_text('[text]', color='blue')}"
            f" {get_bolded_text(f'{crumbs_str}New text:')}\n{text}",
        )

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/callbacks/tracers/logging.py`

This file contains 57 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `logging`
- `typing import Any`
- `uuid import UUID`
- `langchain_core.exceptions import TracerException`
- `langchain_core.tracers.stdout import FunctionCallbackHandler`
- `langchain_core.utils.input import get_bolded_text, get_colored_text`
- `typing_extensions import override`

#### Classes

This file defines the following classes:

- `LoggingCallbackHandler`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/callbacks/tracers/logging.py](../../../../../libs/langchain/langchain_classic/callbacks/tracers/logging.py)
- **Keyword Index**: [logging.py_kw.md](./logging.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

