# Documentation: imports_with_alias_changes.py

## File Metadata

- **Path**: `libs/cli/tests/unit_tests/migrate/cli_runner/cases/imports_with_alias_changes.py`
- **Type**: .py
- **Size**: 911 bytes
- **Lines**: 31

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

## Overview

This is a Python source file: `imports_with_alias_changes.py`

- Imports external modules

### Module Documentation

Handle a test case where the import is updated and may involve an alias change.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_imports_with_alias_changes.py` or `libs_cli_tests_unit_tests_migrate_cli_runner_cases_imports_with_alias_changes_test.py`
