# Documentation: pyproject.toml

## File Metadata

- **Path**: `libs/cli/langchain_cli/package_template/pyproject.toml`
- **Type**: .toml
- **Size**: 486 bytes
- **Lines**: 25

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

## Overview

This is a configuration file in TOML format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_pyproject.toml` or `libs_cli_langchain_cli_package_template_pyproject.toml_test.py`
