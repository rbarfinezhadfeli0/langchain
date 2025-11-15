# Documentation: grit.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/generate/grit.py`
- **Type**: .py
- **Size**: 1341 bytes
- **Lines**: 54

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

## Overview

This is a Python source file: `grit.py`

- Contains function definitions

### Module Documentation

Migration as Grit file.

## Detailed Analysis

### Functions

#### `split_package(package: str)`
- Returns: `tuple[str, str]`

#### `dump_migrations_as_grit(name: str, migration_pairs: list[tuple[str, str]])`
- Returns: `str`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_grit.py` or `libs_cli_langchain_cli_namespaces_migrate_generate_grit_test.py`
