# File Documentation: libs/cli/langchain_cli/project_template/Dockerfile

## File Metadata

- **Path**: `libs/cli/langchain_cli/project_template/Dockerfile`
- **Filename**: `Dockerfile`
- **Extension**: `none`
- **Size**: 389 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/project_template/Dockerfile`.

## Original Source

```text
FROM python:3.11-slim

RUN pip install poetry==1.6.1

RUN poetry config virtualenvs.create false

WORKDIR /code

COPY ./pyproject.toml ./README.md ./poetry.lock* ./

COPY ./packages ./packages

RUN poetry install  --no-interaction --no-ansi --no-root

COPY ./app ./app

RUN poetry install --no-interaction --no-ansi

EXPOSE 8080

CMD exec uvicorn app.server:app --host 0.0.0.0 --port 8080

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/project_template/Dockerfile`

This file contains 22 lines of code/content.

### File Analysis

This file contains 22 lines.

## Related Files

- **Source**: [libs/cli/langchain_cli/project_template/Dockerfile](../../../../libs/cli/langchain_cli/project_template/Dockerfile)
- **Keyword Index**: [Dockerfile_kw.md](./Dockerfile_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

