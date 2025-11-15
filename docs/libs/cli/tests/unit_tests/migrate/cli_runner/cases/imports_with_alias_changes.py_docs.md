# File Documentation: libs/cli/tests/unit_tests/migrate/cli_runner/cases/imports_with_alias_changes.py

## File Metadata

- **Path**: `libs/cli/tests/unit_tests/migrate/cli_runner/cases/imports_with_alias_changes.py`
- **Filename**: `imports_with_alias_changes.py`
- **Extension**: `.py`
- **Size**: 911 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/tests/unit_tests/migrate/cli_runner/cases/imports_with_alias_changes.py`.

## Original Source

```py
"""Handle a test case where the import is updated and may involve an alias change."""

from tests.unit_tests.migrate.cli_runner.case import Case
from tests.unit_tests.migrate.cli_runner.file import File

# The test case right now make sure that if we update the import
# of RunnableMap to RunnableParallel then the code that's using RunnableMap
# should be updated as well (or else we keep importing RunnableMap.)
cases = [
    Case(
        name="Imports",
        source=File(
            "app.py",
            content=[
                "from langchain.runnables import RunnableMap",
                "",
                "chain = RunnableMap({})",
            ],
        ),
        expected=File(
            "app.py",
            content=[
                "from langchain_core.runnables import RunnableMap",
                "",
                "chain = RunnableMap({})",
            ],
        ),
    ),
]
""

```

## High-Level Overview

**File**: `libs/cli/tests/unit_tests/migrate/cli_runner/cases/imports_with_alias_changes.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `tests.unit_tests.migrate.cli_runner.case import Case`
- `tests.unit_tests.migrate.cli_runner.file import File`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/tests/unit_tests/migrate/cli_runner/cases/imports_with_alias_changes.py](../../../../../../../libs/cli/tests/unit_tests/migrate/cli_runner/cases/imports_with_alias_changes.py)
- **Keyword Index**: [imports_with_alias_changes.py_kw.md](./imports_with_alias_changes.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

