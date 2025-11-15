# Documentation: pyproject.toml

## File Metadata

- **Path**: `libs/cli/langchain_cli/project_template/pyproject.toml`
- **Type**: .toml
- **Size**: 462 bytes
- **Lines**: 24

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

## Overview

This is a configuration file in TOML format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_pyproject.toml` or `libs_cli_langchain_cli_project_template_pyproject.toml_test.py`
