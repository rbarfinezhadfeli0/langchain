# File Documentation: libs/langchain/langchain_classic/output_parsers/datetime.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/datetime.py`
- **Filename**: `datetime.py`
- **Extension**: `.py`
- **Size**: 2,132 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/output_parsers/datetime.py`.

## Original Source

```py
from datetime import datetime, timedelta, timezone

from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import BaseOutputParser
from langchain_core.utils import comma_list


class DatetimeOutputParser(BaseOutputParser[datetime]):
    """Parse the output of an LLM call to a datetime."""

    format: str = "%Y-%m-%dT%H:%M:%S.%fZ"
    """The string value that is used as the datetime format.

    Update this to match the desired datetime format for your application.
    """

    def get_format_instructions(self) -> str:
        """Returns the format instructions for the given format."""
        if self.format == "%Y-%m-%dT%H:%M:%S.%fZ":
            examples = comma_list(
                [
                    "2023-07-04T14:30:00.000000Z",
                    "1999-12-31T23:59:59.999999Z",
                    "2025-01-01T00:00:00.000000Z",
                ],
            )
        else:
            try:
                now = datetime.now(tz=timezone.utc)
                examples = comma_list(
                    [
                        now.strftime(self.format),
                        (now.replace(year=now.year - 1)).strftime(self.format),
                        (now - timedelta(days=1)).strftime(self.format),
                    ],
                )
            except ValueError:
                # Fallback if the format is very unusual
                examples = f"e.g., a valid string in the format {self.format}"

        return (
            f"Write a datetime string that matches the "
            f"following pattern: '{self.format}'.\n\n"
            f"Examples: {examples}\n\n"
            f"Return ONLY this string, no other words!"
        )

    def parse(self, response: str) -> datetime:
        """Parse a string into a datetime object."""
        try:
            return datetime.strptime(response.strip(), self.format)  # noqa: DTZ007
        except ValueError as e:
            msg = f"Could not parse datetime string: {response}"
            raise OutputParserException(msg) from e

    @property
    def _type(self) -> str:
        return "datetime"

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/output_parsers/datetime.py`

This file contains 59 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `datetime import datetime, timedelta, timezone`
- `langchain_core.exceptions import OutputParserException`
- `langchain_core.output_parsers import BaseOutputParser`
- `langchain_core.utils import comma_list`

#### Classes

This file defines the following classes:

- `DatetimeOutputParser`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/output_parsers/datetime.py](../../../../libs/langchain/langchain_classic/output_parsers/datetime.py)
- **Keyword Index**: [datetime.py_kw.md](./datetime.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

