# File Documentation: libs/cli/langchain_cli/project_template/app/server.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/project_template/app/server.py`
- **Filename**: `server.py`
- **Extension**: `.py`
- **Size**: 444 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/project_template/app/server.py`.

## Original Source

```py
"""Chain server."""

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from langserve import add_routes

app = FastAPI()


@app.get("/")
async def _redirect_root_to_docs() -> RedirectResponse:
    return RedirectResponse("/docs")


# Edit this to add the chain you want to add
add_routes(app, NotImplemented)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)  # noqa: S104

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/project_template/app/server.py`

This file contains 22 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `fastapi import FastAPI`
- `fastapi.responses import RedirectResponse`
- `langserve import add_routes`

## Related Files

- **Source**: [libs/cli/langchain_cli/project_template/app/server.py](../../../../../libs/cli/langchain_cli/project_template/app/server.py)
- **Keyword Index**: [server.py_kw.md](./server.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

