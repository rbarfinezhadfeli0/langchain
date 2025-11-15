# Documentation: find_replace.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/utils/find_replace.py`
- **Type**: .py
- **Size**: 1185 bytes
- **Lines**: 44

## Original Source

```py
"""Find and replace text in files."""

from pathlib import Path


def find_and_replace(source: str, replacements: dict[str, str]) -> str:
    """Find and replace text in a string.

    Args:
        source: The source string.
        replacements: A dictionary of `{find: replace}` pairs.

    Returns:
        The modified string.
    """
    rtn = source

    # replace keys in deterministic alphabetical order
    finds = sorted(replacements.keys())
    for find in finds:
        replace = replacements[find]
        rtn = rtn.replace(find, replace)
    return rtn


def replace_file(source: Path, replacements: dict[str, str]) -> None:
    """Replace text in a file."""
    try:
        content = source.read_text()
    except UnicodeDecodeError:
        # binary file
        return
    new_content = find_and_replace(content, replacements)
    if new_content != content:
        source.write_text(new_content)


def replace_glob(parent: Path, glob: str, replacements: dict[str, str]) -> None:
    """Replace text in files matching a glob pattern."""
    for file in parent.glob(glob):
        if not file.is_file():
            continue
        replace_file(file, replacements)

```

## Overview

This is a Python source file: `find_replace.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Find and replace text in files.

## Detailed Analysis

### Functions

#### `find_and_replace(source: str, replacements: dict[str, str])`
- Returns: `str`

#### `replace_file(source: Path, replacements: dict[str, str])`
- Returns: `None`

#### `replace_glob(parent: Path, glob: str, replacements: dict[str, str])`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_find_replace.py` or `libs_cli_langchain_cli_utils_find_replace_test.py`
