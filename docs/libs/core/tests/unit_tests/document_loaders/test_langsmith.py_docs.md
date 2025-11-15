# File Documentation: libs/core/tests/unit_tests/document_loaders/test_langsmith.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/document_loaders/test_langsmith.py`
- **Filename**: `test_langsmith.py`
- **Extension**: `.py`
- **Size**: 1,660 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/document_loaders/test_langsmith.py`.

## Original Source

```py
import datetime
import uuid
from unittest.mock import MagicMock, patch

from langsmith.schemas import Example

from langchain_core.document_loaders import LangSmithLoader
from langchain_core.documents import Document


def test_init() -> None:
    LangSmithLoader(api_key="secret")


EXAMPLES = [
    Example(
        inputs={"first": {"second": "foo"}},
        outputs={"res": "a"},
        dataset_id=uuid.uuid4(),
        id=uuid.uuid4(),
        created_at=datetime.datetime.now(datetime.timezone.utc),
    ),
    Example(
        inputs={"first": {"second": "bar"}},
        outputs={"res": "b"},
        dataset_id=uuid.uuid4(),
        id=uuid.uuid4(),
        created_at=datetime.datetime.now(datetime.timezone.utc),
    ),
    Example(
        inputs={"first": {"second": "baz"}},
        outputs={"res": "c"},
        dataset_id=uuid.uuid4(),
        id=uuid.uuid4(),
        created_at=datetime.datetime.now(datetime.timezone.utc),
    ),
]


@patch("langsmith.Client.list_examples", MagicMock(return_value=iter(EXAMPLES)))
def test_lazy_load() -> None:
    loader = LangSmithLoader(
        api_key="dummy",
        dataset_id="mock",
        content_key="first.second",
        format_content=(lambda x: x.upper()),
    )
    expected = []
    for example in EXAMPLES:
        metadata = {
            k: v if not v or isinstance(v, dict) else str(v)
            for k, v in example.dict().items()
        }
        expected.append(
            Document(example.inputs["first"]["second"].upper(), metadata=metadata)
            if example.inputs
            else None
        )
    actual = list(loader.lazy_load())
    assert expected == actual

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/document_loaders/test_langsmith.py`

This file contains 61 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `datetime`
- `uuid`
- `unittest.mock import MagicMock, patch`
- `langsmith.schemas import Example`
- `langchain_core.document_loaders import LangSmithLoader`
- `langchain_core.documents import Document`

#### Functions

This file defines the following functions:

- `test_init()`
- `test_lazy_load()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/document_loaders/test_langsmith.py](../../../../../libs/core/tests/unit_tests/document_loaders/test_langsmith.py)
- **Keyword Index**: [test_langsmith.py_kw.md](./test_langsmith.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

