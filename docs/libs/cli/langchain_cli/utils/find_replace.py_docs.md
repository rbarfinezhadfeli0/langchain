# File Documentation: libs/cli/langchain_cli/utils/find_replace.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/utils/find_replace.py`
- **Filename**: `find_replace.py`
- **Extension**: `.py`
- **Size**: 1,185 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/utils/find_replace.py`.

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

## High-Level Overview

**File**: `libs/cli/langchain_cli/utils/find_replace.py`

This file contains 44 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pathlib import Path`

#### Functions

This file defines the following functions:

- `find_and_replace(source: str, replacements: dict[str, str])`
- `replace_file(source: Path, replacements: dict[str, str])`
- `replace_glob(parent: Path, glob: str, replacements: dict[str, str])`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/utils/find_replace.py](../../../../libs/cli/langchain_cli/utils/find_replace.py)
- **Keyword Index**: [find_replace.py_kw.md](./find_replace.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

