# File Documentation: libs/cli/langchain_cli/project_template/pyproject.toml

## File Metadata

- **Path**: `libs/cli/langchain_cli/project_template/pyproject.toml`
- **Filename**: `pyproject.toml`
- **Extension**: `.toml`
- **Size**: 462 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/project_template/pyproject.toml`.

## Original Source

```toml
[tool.poetry]
name = "__app_name__"
version = "0.1.0"
description = ""
authors = ["Your Name <you@example.com>"]
readme = "README.md"
packages = [
    { include = "app" },
]

[tool.poetry.dependencies]
python = "^3.11"
uvicorn = "^0.23.2"
langserve = {extras = ["server"], version = ">=0.0.30"}
pydantic = "<2"


[tool.poetry.group.dev.dependencies]
langchain-cli = ">=0.0.15"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/project_template/pyproject.toml`

This file contains 24 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.toml` format.

The file contains 24 lines of configuration data.

## Related Files

- **Source**: [libs/cli/langchain_cli/project_template/pyproject.toml](../../../../libs/cli/langchain_cli/project_template/pyproject.toml)
- **Keyword Index**: [pyproject.toml_kw.md](./pyproject.toml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

