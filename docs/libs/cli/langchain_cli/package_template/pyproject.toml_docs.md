# File Documentation: libs/cli/langchain_cli/package_template/pyproject.toml

## File Metadata

- **Path**: `libs/cli/langchain_cli/package_template/pyproject.toml`
- **Filename**: `pyproject.toml`
- **Extension**: `.toml`
- **Size**: 486 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/package_template/pyproject.toml`.

## Original Source

```toml
[build-system]
requires = [ "poetry-core",]
build-backend = "poetry.core.masonry.api"

[tool.poetry]
name = "__package_name__"
version = "0.0.1"
description = ""
authors = []
readme = "README.md"

[tool.langserve]
export_module = "__module_name__"
export_attr = "chain"

[tool.poetry.dependencies]
python = ">=3.9,<4.0"
langchain-core = "^0.3.15"
langchain-openai = ">=0.0.1"

[tool.poetry.group.dev.dependencies]
langchain-cli = ">=0.0.4"
fastapi = "^0.104.0"
sse-starlette = "^1.6.5"

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/package_template/pyproject.toml`

This file contains 25 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.toml` format.

The file contains 25 lines of configuration data.

## Related Files

- **Source**: [libs/cli/langchain_cli/package_template/pyproject.toml](../../../../libs/cli/langchain_cli/package_template/pyproject.toml)
- **Keyword Index**: [pyproject.toml_kw.md](./pyproject.toml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

