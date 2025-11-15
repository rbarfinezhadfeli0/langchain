# File Documentation: libs/langchain/langchain_classic/runnables/hub.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/runnables/hub.py`
- **Filename**: `hub.py`
- **Extension**: `.py`
- **Size**: 1,496 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/runnables/hub.py`.

## Original Source

```py
from typing import Any

from langchain_core.runnables.base import RunnableBindingBase
from langchain_core.runnables.utils import Input, Output


class HubRunnable(RunnableBindingBase[Input, Output]):  # type: ignore[no-redef]
    """An instance of a runnable stored in the LangChain Hub."""

    owner_repo_commit: str

    def __init__(
        self,
        owner_repo_commit: str,
        *,
        api_url: str | None = None,
        api_key: str | None = None,
        **kwargs: Any,
    ) -> None:
        """Initialize the `HubRunnable`.

        Args:
            owner_repo_commit: The full name of the prompt to pull from in the format of
                `owner/prompt_name:commit_hash` or `owner/prompt_name`
                or just `prompt_name` if it's your own prompt.
            api_url: The URL of the LangChain Hub API.
                Defaults to the hosted API service if you have an api key set,
                or a localhost instance if not.
            api_key: The API key to use to authenticate with the LangChain Hub API.
            **kwargs: Additional keyword arguments to pass to the parent class.
        """
        from langchain_classic.hub import pull

        pulled = pull(owner_repo_commit, api_url=api_url, api_key=api_key)
        super_kwargs = {
            "kwargs": {},
            "config": {},
            **kwargs,
            "bound": pulled,
            "owner_repo_commit": owner_repo_commit,
        }
        super().__init__(**super_kwargs)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/runnables/hub.py`

This file contains 43 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.runnables.base import RunnableBindingBase`
- `langchain_core.runnables.utils import Input, Output`

#### Classes

This file defines the following classes:

- `HubRunnable`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/runnables/hub.py](../../../../libs/langchain/langchain_classic/runnables/hub.py)
- **Keyword Index**: [hub.py_kw.md](./hub.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

