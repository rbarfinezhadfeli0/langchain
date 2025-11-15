# Documentation: libs/langchain/langchain_classic/memory/vectorstore.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/memory/vectorstore.py`
- **Type**: .py
- **Size**: 4247 bytes (4.15 KB)
- **Lines**: 123
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Class for a VectorStore-backed memory object."""

from collections.abc import Sequence
from typing import Any

from langchain_core._api import deprecated
from langchain_core.documents import Document
from langchain_core.vectorstores import VectorStoreRetriever
from pydantic import Field

from langchain_classic.base_memory import BaseMemory
from langchain_classic.memory.utils import get_prompt_input_key


@deprecated(
    since="0.3.1",
    removal="1.0.0",
    message=(
        "Please see the migration guide at: "
        "https://python.langchain.com/docs/versions/migrating_memory/"
    ),
)
class VectorStoreRetrieverMemory(BaseMemory):
    """Vector Store Retriever Memory.

    Store the conversation history in a vector store and retrieves the relevant
    parts of past conversation based on the input.
    """

    retriever: VectorStoreRetriever = Field(exclude=True)
    """VectorStoreRetriever object to connect to."""

    memory_key: str = "history"
    """Key name to locate the memories in the result of load_memory_variables."""

    input_key: str | None = None
    """Key name to index the inputs to load_memory_variables."""

    return_docs: bool = False
    """Whether or not to return the result of querying the database directly."""

    exclude_input_keys: Sequence[str] = Field(default_factory=tuple)
    """Input keys to exclude in addition to memory key when constructing the document"""

    @property
    def memory_variables(self) -> list[str]:
        """The list of keys emitted from the load_memory_variables method."""
        return [self.memory_key]

    def _get_prompt_input_key(self, inputs: dict[str, Any]) -> str:
        """Get the input key for the prompt."""
        if self.input_key is None:
            return get_prompt_input_key(inputs, self.memory_variables)
        return self.input_key

    def _documents_to_memory_variables(
        self,
        docs: list[Document],
    ) -> dict[str, list[Document] | str]:
        result: list[Document] | str
        if not self.return_docs:
            result = "\n".join([doc.page_content for doc in docs])
        else:
            result = docs
        return {self.memory_key: result}

    def load_memory_variables(
        self,
        inputs: dict[str, Any],
    ) -> dict[str, list[Document] | str]:
        """Return history buffer."""
        input_key = self._get_prompt_input_key(inputs)
        query = inputs[input_key]
        docs = self.retriever.invoke(query)
        return self._documents_to_memory_variables(docs)

    async def aload_memory_variables(
        self,
        inputs: dict[str, Any],
    ) -> dict[str, list[Document] | str]:
        """Return history buffer."""
        input_key = self._get_prompt_input_key(inputs)
        query = inputs[input_key]
        docs = await self.retriever.ainvoke(query)
        return self._documents_to_memory_variables(docs)

    def _form_documents(
        self,
        inputs: dict[str, Any],
        outputs: dict[str, str],
    ) -> list[Document]:
        """Format context from this conversation to buffer."""
        # Each document should only include the current turn, not the chat history
        exclude = set(self.exclude_input_keys)
        exclude.add(self.memory_key)
        filtered_inputs = {k: v for k, v in inputs.items() if k not in exclude}
        texts = [
            f"{k}: {v}"
            for k, v in list(filtered_inputs.items()) + list(outputs.items())
        ]
        page_content = "\n".join(texts)
        return [Document(page_content=page_content)]

    def save_context(self, inputs: dict[str, Any], outputs: dict[str, str]) -> None:
        """Save context from this conversation to buffer."""
        documents = self._form_documents(inputs, outputs)
        self.retriever.add_documents(documents)

    async def asave_context(
        self,
        inputs: dict[str, Any],
        outputs: dict[str, str],
    ) -> None:
        """Save context from this conversation to buffer."""
        documents = self._form_documents(inputs, outputs)
        await self.retriever.aadd_documents(documents)

    def clear(self) -> None:
        """Nothing to clear."""

    async def aclear(self) -> None:
        """Nothing to clear."""

```

---

## High-Level Overview

**Module Description:**
Class for a VectorStore-backed memory object.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 7 function definitions

---

## Detailed Walkthrough

### Classes

#### `VectorStoreRetrieverMemory` (line 23)

Vector Store Retriever Memory.

Store the conversation history in a vector store and retrieves the relevant
parts of past conversation based on the input.

**Methods**: `memory_variables`, `_get_prompt_input_key`, `_documents_to_memory_variables`, `load_memory_variables`, `_form_documents`, `save_context`, `clear`

### Functions

#### `memory_variables(self)` (line 46)

The list of keys emitted from the load_memory_variables method.

#### `_get_prompt_input_key(self, inputs)` (line 50)

Get the input key for the prompt.

#### `_documents_to_memory_variables(self, docs)` (line 56)

#### `load_memory_variables(self, inputs)` (line 67)

Return history buffer.

#### `_form_documents(self, inputs, outputs)` (line 87)

Format context from this conversation to buffer.

#### `save_context(self, inputs, outputs)` (line 104)

Save context from this conversation to buffer.

#### `clear(self)` (line 118)

Nothing to clear.

### Dependencies

**Imported modules:**
- `collections.abc.Sequence`
- `langchain_classic.base_memory.BaseMemory`
- `langchain_classic.memory.utils.get_prompt_input_key`
- `langchain_core._api.deprecated`
- `langchain_core.documents.Document`
- `langchain_core.vectorstores.VectorStoreRetriever`
- `pydantic.Field`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/memory/vectorstore_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
