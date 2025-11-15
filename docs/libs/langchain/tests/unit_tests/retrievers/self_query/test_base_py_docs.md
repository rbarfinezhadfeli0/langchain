# Documentation: libs/langchain/tests/unit_tests/retrievers/self_query/test_base.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/retrievers/self_query/test_base.py`
- **Type**: .py
- **Size**: 4021 bytes (3.93 KB)
- **Lines**: 149
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from typing import Any

import pytest
from langchain_core.callbacks.manager import (
    AsyncCallbackManagerForRetrieverRun,
    CallbackManagerForRetrieverRun,
)
from langchain_core.documents import Document
from langchain_core.structured_query import (
    Comparator,
    Comparison,
    Operation,
    Operator,
    StructuredQuery,
    Visitor,
)
from typing_extensions import override

from langchain_classic.chains.query_constructor.schema import AttributeInfo
from langchain_classic.retrievers import SelfQueryRetriever
from tests.unit_tests.indexes.test_indexing import InMemoryVectorStore
from tests.unit_tests.llms.fake_llm import FakeLLM


class FakeTranslator(Visitor):
    allowed_comparators = (
        Comparator.EQ,
        Comparator.NE,
        Comparator.LT,
        Comparator.LTE,
        Comparator.GT,
        Comparator.GTE,
        Comparator.CONTAIN,
        Comparator.LIKE,
    )
    allowed_operators = (Operator.AND, Operator.OR, Operator.NOT)

    def _format_func(self, func: Operator | Comparator) -> str:
        self._validate_func(func)
        return f"${func.value}"

    def visit_operation(self, operation: Operation) -> dict:
        args = [arg.accept(self) for arg in operation.arguments]
        return {self._format_func(operation.operator): args}

    def visit_comparison(self, comparison: Comparison) -> dict:
        return {
            comparison.attribute: {
                self._format_func(comparison.comparator): comparison.value,
            },
        }

    def visit_structured_query(
        self,
        structured_query: StructuredQuery,
    ) -> tuple[str, dict]:
        if structured_query.filter is None:
            kwargs = {}
        else:
            kwargs = {"filter": structured_query.filter.accept(self)}
        return structured_query.query, kwargs


class InMemoryVectorstoreWithSearch(InMemoryVectorStore):
    @override
    def similarity_search(
        self,
        query: str,
        k: int = 4,
        **kwargs: Any,
    ) -> list[Document]:
        res = self.store.get(query)
        if res is None:
            return []
        return [res]


@pytest.fixture
def fake_llm() -> FakeLLM:
    return FakeLLM(
        queries={
            "1": """```json
{
    "query": "test",
    "filter": null
}
```""",
            "bar": "baz",
        },
        sequential_responses=True,
    )


@pytest.fixture
def fake_vectorstore() -> InMemoryVectorstoreWithSearch:
    vectorstore = InMemoryVectorstoreWithSearch()
    vectorstore.add_documents(
        [
            Document(
                page_content="test",
                metadata={
                    "foo": "bar",
                },
            ),
        ],
        ids=["test"],
    )
    return vectorstore


@pytest.fixture
def fake_self_query_retriever(
    fake_llm: FakeLLM,
    fake_vectorstore: InMemoryVectorstoreWithSearch,
) -> SelfQueryRetriever:
    return SelfQueryRetriever.from_llm(
        llm=fake_llm,
        vectorstore=fake_vectorstore,
        document_contents="test",
        metadata_field_info=[
            AttributeInfo(
                name="foo",
                type="string",
                description="test",
            ),
        ],
        structured_query_translator=FakeTranslator(),
    )


def test__get_relevant_documents(fake_self_query_retriever: SelfQueryRetriever) -> None:
    relevant_documents = fake_self_query_retriever._get_relevant_documents(
        "foo",
        run_manager=CallbackManagerForRetrieverRun.get_noop_manager(),
    )
    assert len(relevant_documents) == 1
    assert relevant_documents[0].metadata["foo"] == "bar"


async def test__aget_relevant_documents(
    fake_self_query_retriever: SelfQueryRetriever,
) -> None:
    relevant_documents = await fake_self_query_retriever._aget_relevant_documents(
        "foo",
        run_manager=AsyncCallbackManagerForRetrieverRun.get_noop_manager(),
    )
    assert len(relevant_documents) == 1
    assert relevant_documents[0].metadata["foo"] == "bar"

```

---

## High-Level Overview

**Summary:**
- **Imports**: 16 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 9 function definitions

---

## Detailed Walkthrough

### Classes

#### `FakeTranslator` (line 25)

**Methods**: `_format_func`, `visit_operation`, `visit_comparison`, `visit_structured_query`

#### `InMemoryVectorstoreWithSearch` (line 64)

**Methods**: `similarity_search`

### Functions

#### `fake_llm()` (line 79)

#### `fake_vectorstore()` (line 95)

#### `fake_self_query_retriever(fake_llm, fake_vectorstore)` (line 112)

#### `test__get_relevant_documents(fake_self_query_retriever)` (line 131)

#### `_format_func(self, func)` (line 38)

#### `visit_operation(self, operation)` (line 42)

#### `visit_comparison(self, comparison)` (line 46)

#### `visit_structured_query(self, structured_query)` (line 53)

#### `similarity_search(self, query, k)` (line 66)

### Dependencies

**Imported modules:**
- `langchain_classic.chains.query_constructor.schema.AttributeInfo`
- `langchain_classic.retrievers.SelfQueryRetriever`
- `langchain_core.callbacks.manager.AsyncCallbackManagerForRetrieverRun`
- `langchain_core.callbacks.manager.CallbackManagerForRetrieverRun`
- `langchain_core.documents.Document`
- `langchain_core.structured_query.Comparator`
- `langchain_core.structured_query.Comparison`
- `langchain_core.structured_query.Operation`
- `langchain_core.structured_query.Operator`
- `langchain_core.structured_query.StructuredQuery`
- `langchain_core.structured_query.Visitor`
- `pytest`
- `tests.unit_tests.indexes.test_indexing.InMemoryVectorStore`
- `tests.unit_tests.llms.fake_llm.FakeLLM`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/retrievers/self_query/test_base.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
