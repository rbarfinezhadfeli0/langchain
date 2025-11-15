# Documentation: libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit.py`
- **Type**: .py
- **Size**: 3239 bytes (3.16 KB)
- **Lines**: 98
- **Last Modified**: 1763196664.0

---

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

---

## High-Level Overview

**Module Description:**
Toolkit for interacting with a vector store.

**Summary:**
- **Imports**: 10 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Classes

#### `VectorStoreInfo` (line 10)

Information about a `VectorStore`.

#### `VectorStoreToolkit` (line 22)

Toolkit for interacting with a `VectorStore`.

**Methods**: `get_tools`

#### `VectorStoreRouterToolkit` (line 65)

Toolkit for routing between Vector Stores.

**Methods**: `get_tools`

### Functions

#### `get_tools(self)` (line 32)

Get the tools in the toolkit.

#### `get_tools(self)` (line 75)

Get the tools in the toolkit.

### Dependencies

**Imported modules:**
- `langchain_community.tools.vectorstore.tool.VectorStoreQATool`
- `langchain_community.tools.vectorstore.tool.VectorStoreQAWithSourcesTool`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.tools.BaseTool`
- `langchain_core.tools.base.BaseToolkit`
- `langchain_core.vectorstores.VectorStore`
- `pydantic.BaseModel`
- `pydantic.ConfigDict`
- `pydantic.Field`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/toolkit_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
