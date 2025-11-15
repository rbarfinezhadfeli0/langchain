# File Documentation: libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py`
- **Filename**: `toolkit.py`
- **Extension**: `.py`
- **Size**: 3,239 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py`.

## Original Source

```py
"""Toolkit for interacting with a vector store."""

from langchain_core.language_models import BaseLanguageModel
from langchain_core.tools import BaseTool
from langchain_core.tools.base import BaseToolkit
from langchain_core.vectorstores import VectorStore
from pydantic import BaseModel, ConfigDict, Field


class VectorStoreInfo(BaseModel):
    """Information about a `VectorStore`."""

    vectorstore: VectorStore = Field(exclude=True)
    name: str
    description: str

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )


class VectorStoreToolkit(BaseToolkit):
    """Toolkit for interacting with a `VectorStore`."""

    vectorstore_info: VectorStoreInfo = Field(exclude=True)
    llm: BaseLanguageModel

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    def get_tools(self) -> list[BaseTool]:
        """Get the tools in the toolkit."""
        try:
            from langchain_community.tools.vectorstore.tool import (
                VectorStoreQATool,
                VectorStoreQAWithSourcesTool,
            )
        except ImportError as e:
            msg = "You need to install langchain-community to use this toolkit."
            raise ImportError(msg) from e
        description = VectorStoreQATool.get_description(
            self.vectorstore_info.name,
            self.vectorstore_info.description,
        )
        qa_tool = VectorStoreQATool(
            name=self.vectorstore_info.name,
            description=description,
            vectorstore=self.vectorstore_info.vectorstore,
            llm=self.llm,
        )
        description = VectorStoreQAWithSourcesTool.get_description(
            self.vectorstore_info.name,
            self.vectorstore_info.description,
        )
        qa_with_sources_tool = VectorStoreQAWithSourcesTool(
            name=f"{self.vectorstore_info.name}_with_sources",
            description=description,
            vectorstore=self.vectorstore_info.vectorstore,
            llm=self.llm,
        )
        return [qa_tool, qa_with_sources_tool]


class VectorStoreRouterToolkit(BaseToolkit):
    """Toolkit for routing between Vector Stores."""

    vectorstores: list[VectorStoreInfo] = Field(exclude=True)
    llm: BaseLanguageModel

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    def get_tools(self) -> list[BaseTool]:
        """Get the tools in the toolkit."""
        tools: list[BaseTool] = []
        try:
            from langchain_community.tools.vectorstore.tool import (
                VectorStoreQATool,
            )
        except ImportError as e:
            msg = "You need to install langchain-community to use this toolkit."
            raise ImportError(msg) from e
        for vectorstore_info in self.vectorstores:
            description = VectorStoreQATool.get_description(
                vectorstore_info.name,
                vectorstore_info.description,
            )
            qa_tool = VectorStoreQATool(
                name=vectorstore_info.name,
                description=description,
                vectorstore=vectorstore_info.vectorstore,
                llm=self.llm,
            )
            tools.append(qa_tool)
        return tools

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py`

This file contains 98 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models import BaseLanguageModel`
- `langchain_core.tools import BaseTool`
- `langchain_core.tools.base import BaseToolkit`
- `langchain_core.vectorstores import VectorStore`
- `pydantic import BaseModel, ConfigDict, Field`

#### Classes

This file defines the following classes:

- `VectorStoreInfo`
- `VectorStoreToolkit`
- `VectorStoreRouterToolkit`

#### Documentation

This file contains 6 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py](../../../../../../libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py)
- **Keyword Index**: [toolkit.py_kw.md](./toolkit.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

