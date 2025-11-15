# File Documentation: libs/cli/tests/unit_tests/migrate/generate/test_partner_migrations.py

## File Metadata

- **Path**: `libs/cli/tests/unit_tests/migrate/generate/test_partner_migrations.py`
- **Filename**: `test_partner_migrations.py`
- **Extension**: `.py`
- **Size**: 1,787 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/tests/unit_tests/migrate/generate/test_partner_migrations.py`.

## Original Source

```py
import pytest

from langchain_cli.namespaces.migrate.generate.partner import (
    get_migrations_for_partner_package,
)

pytest.importorskip(modname="langchain_openai")


def test_generate_migrations() -> None:
    migrations = get_migrations_for_partner_package("langchain_openai")
    if migrations != [
        ("langchain_community.llms.openai.OpenAI", "langchain_openai.OpenAI"),
        ("langchain_community.llms.openai.AzureOpenAI", "langchain_openai.AzureOpenAI"),
        (
            "langchain_community.embeddings.openai.OpenAIEmbeddings",
            "langchain_openai.OpenAIEmbeddings",
        ),
        (
            "langchain_community.embeddings.azure_openai.AzureOpenAIEmbeddings",
            "langchain_openai.AzureOpenAIEmbeddings",
        ),
        (
            "langchain_community.chat_models.openai.ChatOpenAI",
            "langchain_openai.ChatOpenAI",
        ),
        (
            "langchain_community.chat_models.azure_openai.AzureChatOpenAI",
            "langchain_openai.AzureChatOpenAI",
        ),
        ("langchain_community.llms.AzureOpenAI", "langchain_openai.AzureOpenAI"),
        ("langchain_community.llms.OpenAI", "langchain_openai.OpenAI"),
        (
            "langchain_community.embeddings.AzureOpenAIEmbeddings",
            "langchain_openai.AzureOpenAIEmbeddings",
        ),
        (
            "langchain_community.embeddings.OpenAIEmbeddings",
            "langchain_openai.OpenAIEmbeddings",
        ),
        (
            "langchain_community.chat_models.AzureChatOpenAI",
            "langchain_openai.AzureChatOpenAI",
        ),
        ("langchain_community.chat_models.ChatOpenAI", "langchain_openai.ChatOpenAI"),
    ]:
        msg = "Migrations do not match expected result"
        raise ValueError(msg)

```

## High-Level Overview

**File**: `libs/cli/tests/unit_tests/migrate/generate/test_partner_migrations.py`

This file contains 49 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_cli.namespaces.migrate.generate.partner import (`

#### Functions

This file defines the following functions:

- `test_generate_migrations()`

## Related Files

- **Source**: [libs/cli/tests/unit_tests/migrate/generate/test_partner_migrations.py](../../../../../../libs/cli/tests/unit_tests/migrate/generate/test_partner_migrations.py)
- **Keyword Index**: [test_partner_migrations.py_kw.md](./test_partner_migrations.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

