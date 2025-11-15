# File Documentation: libs/partners/groq/pyproject.toml

## File Metadata

- **Path**: `libs/partners/groq/pyproject.toml`
- **Filename**: `pyproject.toml`
- **Extension**: `.toml`
- **Size**: 2,872 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/groq/pyproject.toml`.

## Original Source

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "langchain-groq"
description = "An integration package connecting Groq and LangChain"
license = { text = "MIT" }
readme = "README.md"
authors = []

version = "1.0.1"
requires-python = ">=3.10.0,<4.0.0"
dependencies = [
    "langchain-core>=1.0.2,<2.0.0",
    "groq>=0.30.0,<1.0.0"
]

[project.urls]
Homepage = "https://docs.langchain.com/oss/python/integrations/providers/groq"
Documentation = "https://reference.langchain.com/python/integrations/langchain_groq/"
Source = "https://github.com/langchain-ai/langchain/tree/master/libs/partners/groq"
Changelog = "https://github.com/langchain-ai/langchain/releases?q=%22langchain-groq%22"
Twitter = "https://x.com/LangChainAI"
Slack = "https://www.langchain.com/join-community"
Reddit = "https://www.reddit.com/r/LangChain/"

[dependency-groups]
test = [
    "pytest>=7.3.0,<8.0.0",
    "pytest-mock>=3.10.0,<4.0.0",
    "pytest-watcher>=0.3.4,<1.0.0",
    "pytest-asyncio>=0.21.1,<1.0.0",
    "pytest-retry>=1.7.0,<1.8.0",
    "langchain-core",
    "langchain-tests",
]
lint = ["ruff>=0.13.1,<0.14.0"]
dev = ["langchain-core"]
test_integration = ["langchain-core"]
typing = [
    "mypy>=1.10.0,<2.0.0",
    "langchain-core"
]

[tool.uv.sources]
langchain-core = { path = "../../core", editable = true }
langchain-tests = { path = "../../standard-tests", editable = true }

[tool.mypy]
disallow_untyped_defs = "True"

[tool.ruff.format]
docstring-code-format = true
docstring-code-line-length = 100

[tool.ruff.lint]
select = ["ALL"]
ignore = [
    "COM812",  # Messes with the formatter
    "ISC001",  # Messes with the formatter
    "PERF203", # Rarely useful
    "S112",    # Rarely useful
    "RUF012",  # Doesn't play well with Pydantic
    "SLF001",  # Private member access
    "PLR0911",
    "PLR0912",
    "C901",

    # TODO
    "ERA001",
    "ANN401",
    "BLE001",
    "TC002",
    "TC003",
]
unfixable = ["B028"] # People should intentionally tune the stacklevel

[tool.ruff.lint.pydocstyle]
convention = "google"
ignore-var-parameters = true  # ignore missing documentation for *args and **kwargs parameters

[tool.coverage.run]
omit = ["tests/*"]

[tool.pytest.ini_options]
addopts = "--strict-markers --strict-config --durations=5"
markers = [
    "compile: mark placeholder test used to compile integration tests without running them",
    "scheduled: mark tests to run in scheduled testing",
    "retry: retry test if it fails",
]
asyncio_mode = "auto"

[tool.ruff.lint.extend-per-file-ignores]
"tests/**/*.py" = [
    "S101", # Tests need assertions
    "S311", # Standard pseudo-random generators are not suitable for cryptographic purposes
    "PT011",
    "PT030",
    "PT031",
    "PLR2004",
    "ANN401",
    "ARG001",
    "ARG002",

    # TODO
    "D",
]
"scripts/*.py" = [
    "INP001",   # Not a package
]

```

## High-Level Overview

**File**: `libs/partners/groq/pyproject.toml`

This file contains 113 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.toml` format.

The file contains 113 lines of configuration data.

## Related Files

- **Source**: [libs/partners/groq/pyproject.toml](../../../libs/partners/groq/pyproject.toml)
- **Keyword Index**: [pyproject.toml_kw.md](./pyproject.toml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

