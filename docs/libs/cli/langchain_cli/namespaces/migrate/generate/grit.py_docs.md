# File Documentation: libs/cli/langchain_cli/namespaces/migrate/generate/grit.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/generate/grit.py`
- **Filename**: `grit.py`
- **Extension**: `.py`
- **Size**: 1,341 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/namespaces/migrate/generate/grit.py`.

## Original Source

```py
"""Migration as Grit file."""


def split_package(package: str) -> tuple[str, str]:
    """Split a package name into the containing package and the final name.

    Args:
        package: The full package name.

    Returns:
        A tuple of `(containing_package, final_name)`.
    """
    parts = package.split(".")
    return ".".join(parts[:-1]), parts[-1]


def dump_migrations_as_grit(name: str, migration_pairs: list[tuple[str, str]]) -> str:
    """Dump the migration pairs as a Grit file.

    Args:
        name: The name of the migration.
        migration_pairs: A list of tuples `(from_module, to_module)`.

    Returns:
        The Grit file as a string.
    """
    remapped = ",\n".join(
        [
            f"""
            [
                `{split_package(from_module)[0]}`,
                `{split_package(from_module)[1]}`,
                `{split_package(to_module)[0]}`,
                `{split_package(to_module)[1]}`
            ]
            """
            for from_module, to_module in migration_pairs
        ],
    )
    pattern_name = f"langchain_migrate_{name}"
    return f"""
language python

// This migration is generated automatically - do not manually edit this file
pattern {pattern_name}() {{
  find_replace_imports(list=[
{remapped}
  ])
}}

// Add this for invoking directly
{pattern_name}()
"""

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/namespaces/migrate/generate/grit.py`

This file contains 54 lines of code/content.

### Python File Analysis

#### Functions

This file defines the following functions:

- `split_package(package: str)`
- `dump_migrations_as_grit(name: str, migration_pairs: list[tuple[str, str]])`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/namespaces/migrate/generate/grit.py](../../../../../../libs/cli/langchain_cli/namespaces/migrate/generate/grit.py)
- **Keyword Index**: [grit.py_kw.md](./grit.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

