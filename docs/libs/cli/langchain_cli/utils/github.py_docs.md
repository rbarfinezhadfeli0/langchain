# File Documentation: libs/cli/langchain_cli/utils/github.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/utils/github.py`
- **Filename**: `github.py`
- **Extension**: `.py`
- **Size**: 1,123 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/utils/github.py`.

## Original Source

```py
"""GitHub utilities."""

from __future__ import annotations

import http.client
import json


def list_packages(*, contains: str | None = None) -> list[str]:
    """List all packages in the langchain repository templates directory.

    Args:
        contains: Optional substring that the package name must contain.

    Returns:
        A list of package names.
    """
    conn = http.client.HTTPSConnection("api.github.com")
    try:
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "langchain-cli",
        }

        conn.request(
            "GET",
            "/repos/langchain-ai/langchain/contents/templates",
            headers=headers,
        )
        res = conn.getresponse()

        res_str = res.read()

        data = json.loads(res_str)
        package_names = [
            p["name"] for p in data if p["type"] == "dir" and p["name"] != "docs"
        ]
        return (
            [p for p in package_names if contains in p] if contains else package_names
        )
    finally:
        conn.close()

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/utils/github.py`

This file contains 44 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `http.client`
- `json`

#### Functions

This file defines the following functions:

- `list_packages(*, contains: str | None = None)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/utils/github.py](../../../../libs/cli/langchain_cli/utils/github.py)
- **Keyword Index**: [github.py_kw.md](./github.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

