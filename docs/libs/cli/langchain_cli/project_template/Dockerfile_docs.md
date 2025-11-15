# Documentation: Dockerfile

## File Metadata

- **Path**: `libs/cli/langchain_cli/project_template/Dockerfile`
- **Type**: no extension
- **Size**: 389 bytes
- **Lines**: 22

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

## Overview

File type: 

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_Dockerfile` or `libs_cli_langchain_cli_project_template_Dockerfile_test.py`
