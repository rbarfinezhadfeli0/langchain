# File Documentation: libs/cli/tests/unit_tests/migrate/cli_runner/folder.py

## File Metadata

- **Path**: `libs/cli/tests/unit_tests/migrate/cli_runner/folder.py`
- **Filename**: `folder.py`
- **Extension**: `.py`
- **Size**: 1,746 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/tests/unit_tests/migrate/cli_runner/folder.py`.

## Original Source

```py
from __future__ import annotations

from typing import TYPE_CHECKING

from .file import File

if TYPE_CHECKING:
    from pathlib import Path


class Folder:
    def __init__(self, name: str, *files: Folder | File) -> None:
        self.name = name
        self._files = files

    @property
    def files(self) -> list[Folder | File]:
        return sorted(self._files, key=lambda f: f.name)

    def create_structure(self, root: Path) -> None:
        path = root / self.name
        path.mkdir()

        for file in self.files:
            if isinstance(file, Folder):
                file.create_structure(path)
            else:
                (path / file.name).write_text(file.content, encoding="utf-8")

    @classmethod
    def from_structure(cls, root: Path) -> Folder:
        name = root.name
        files: list[File | Folder] = []

        for path in root.iterdir():
            if path.is_dir():
                files.append(cls.from_structure(path))
            else:
                files.append(
                    File(path.name, path.read_text(encoding="utf-8").splitlines()),
                )

        return Folder(name, *files)

    def __eq__(self, __value: object, /) -> bool:
        if isinstance(__value, File):
            return False

        if not isinstance(__value, Folder):
            return NotImplemented

        if self.name != __value.name:
            return False

        if len(self.files) != len(__value.files):
            return False

        for self_file, other_file in zip(self.files, __value.files, strict=False):
            if self_file != other_file:
                return False

        return True

    def __hash__(self) -> int:
        return hash((self.name, tuple(self.files)))

```

## High-Level Overview

**File**: `libs/cli/tests/unit_tests/migrate/cli_runner/folder.py`

This file contains 66 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `typing import TYPE_CHECKING`
- `.file import File`

#### Classes

This file defines the following classes:

- `Folder`

## Related Files

- **Source**: [libs/cli/tests/unit_tests/migrate/cli_runner/folder.py](../../../../../../libs/cli/tests/unit_tests/migrate/cli_runner/folder.py)
- **Keyword Index**: [folder.py_kw.md](./folder.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

