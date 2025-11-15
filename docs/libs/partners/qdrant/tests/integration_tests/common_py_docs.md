# Documentation: libs/partners/qdrant/tests/integration_tests/common.py

## File Metadata
- **Path**: `libs/partners/qdrant/tests/integration_tests/common.py`
- **Type**: .py
- **Size**: 3337 bytes (3.26 KB)
- **Lines**: 87
- **Last Modified**: 1763196665.0

---

## Original Source

```py
import requests  # type: ignore[import-untyped]
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from langchain_qdrant import SparseEmbeddings, SparseVector


def qdrant_running_locally() -> bool:
    """Check if Qdrant is running at http://localhost:6333."""
    try:
        response = requests.get("http://localhost:6333", timeout=10.0)
        response_json = response.json()
        return response_json.get("title") == "qdrant - vector search engine"
    except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
        return False


def assert_documents_equals(actual: list[Document], expected: list[Document]) -> None:  # type: ignore[no-untyped-def]
    assert len(actual) == len(expected)

    for actual_doc, expected_doc in zip(actual, expected, strict=False):
        assert actual_doc.page_content == expected_doc.page_content

        assert "_id" in actual_doc.metadata
        assert "_collection_name" in actual_doc.metadata

        actual_doc.metadata.pop("_id")
        actual_doc.metadata.pop("_collection_name")

        assert actual_doc.metadata == expected_doc.metadata


class ConsistentFakeEmbeddings(Embeddings):
    """Fake embeddings which remember all the texts seen so far to return consistent
    vectors for the same texts.
    """

    def __init__(self, dimensionality: int = 10) -> None:
        self.known_texts: list[str] = []
        self.dimensionality = dimensionality

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Return consistent embeddings for each text seen so far."""
        out_vectors = []
        for text in texts:
            if text not in self.known_texts:
                self.known_texts.append(text)
            vector = [1.0] * (self.dimensionality - 1) + [
                float(self.known_texts.index(text))
            ]
            out_vectors.append(vector)
        return out_vectors

    def embed_query(self, text: str) -> list[float]:
        """Return consistent embeddings for the text, if seen before, or a constant
        one if the text is unknown.
        """
        return self.embed_documents([text])[0]


class ConsistentFakeSparseEmbeddings(SparseEmbeddings):
    """Fake sparse embeddings which remembers all the texts seen so far
    "to return consistent vectors for the same texts.
    """

    def __init__(self, dimensionality: int = 25) -> None:
        self.known_texts: list[str] = []
        self.dimensionality = dimensionality

    def embed_documents(self, texts: list[str]) -> list[SparseVector]:
        """Return consistent embeddings for each text seen so far."""
        out_vectors = []
        for text in texts:
            if text not in self.known_texts:
                self.known_texts.append(text)
            index = self.known_texts.index(text)
            indices = [i + index for i in range(self.dimensionality)]
            values = [1.0] * (self.dimensionality - 1) + [float(index)]
            out_vectors.append(SparseVector(indices=indices, values=values))
        return out_vectors

    def embed_query(self, text: str) -> SparseVector:
        """Return consistent embeddings for the text, if seen before, or a constant
        one if the text is unknown.
        """
        return self.embed_documents([text])[0]

```

---

## High-Level Overview

**Module Description:**
Check if Qdrant is running at http://localhost:6333.

**Summary:**
- **Imports**: 5 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 8 function definitions

---

## Detailed Walkthrough

### Classes

#### `ConsistentFakeEmbeddings` (line 33)

Fake embeddings which remember all the texts seen so far to return consistent
vectors for the same texts.

**Methods**: `__init__`, `embed_documents`, `embed_query`

#### `ConsistentFakeSparseEmbeddings` (line 61)

Fake sparse embeddings which remembers all the texts seen so far
"to return consistent vectors for the same texts.

**Methods**: `__init__`, `embed_documents`, `embed_query`

### Functions

#### `qdrant_running_locally()` (line 8)

Check if Qdrant is running at http://localhost:6333.

#### `assert_documents_equals(actual, expected)` (line 18)

#### `__init__(self, dimensionality)` (line 38)

#### `embed_documents(self, texts)` (line 42)

Return consistent embeddings for each text seen so far.

#### `embed_query(self, text)` (line 54)

Return consistent embeddings for the text, if seen before, or a constant
one if the text is unknown.

#### `__init__(self, dimensionality)` (line 66)

#### `embed_documents(self, texts)` (line 70)

Return consistent embeddings for each text seen so far.

#### `embed_query(self, text)` (line 82)

Return consistent embeddings for the text, if seen before, or a constant
one if the text is unknown.

### Dependencies

**Imported modules:**
- `langchain_core.documents.Document`
- `langchain_core.embeddings.Embeddings`
- `langchain_qdrant.SparseEmbeddings`
- `langchain_qdrant.SparseVector`
- `requests`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/qdrant/tests/integration_tests/common_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
