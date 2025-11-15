# File Documentation: libs/partners/openai/tests/unit_tests/test_load.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/test_load.py`
- **Filename**: `test_load.py`
- **Extension**: `.py`
- **Size**: 1,586 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/test_load.py`.

## Original Source

```py
from langchain_core.load import dumpd, dumps, load, loads

from langchain_openai import ChatOpenAI, OpenAI


def test_loads_openai_llm() -> None:
    llm = OpenAI(model="davinci", temperature=0.5, openai_api_key="hello", top_p=0.8)  # type: ignore[call-arg]
    llm_string = dumps(llm)
    llm2 = loads(llm_string, secrets_map={"OPENAI_API_KEY": "hello"})

    assert llm2.dict() == llm.dict()
    llm_string_2 = dumps(llm2)
    assert llm_string_2 == llm_string
    assert isinstance(llm2, OpenAI)


def test_load_openai_llm() -> None:
    llm = OpenAI(model="davinci", temperature=0.5, openai_api_key="hello")  # type: ignore[call-arg]
    llm_obj = dumpd(llm)
    llm2 = load(llm_obj, secrets_map={"OPENAI_API_KEY": "hello"})

    assert llm2.dict() == llm.dict()
    assert dumpd(llm2) == llm_obj
    assert isinstance(llm2, OpenAI)


def test_loads_openai_chat() -> None:
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.5, openai_api_key="hello")  # type: ignore[call-arg]
    llm_string = dumps(llm)
    llm2 = loads(llm_string, secrets_map={"OPENAI_API_KEY": "hello"})

    assert llm2.dict() == llm.dict()
    llm_string_2 = dumps(llm2)
    assert llm_string_2 == llm_string
    assert isinstance(llm2, ChatOpenAI)


def test_load_openai_chat() -> None:
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.5, openai_api_key="hello")  # type: ignore[call-arg]
    llm_obj = dumpd(llm)
    llm2 = load(llm_obj, secrets_map={"OPENAI_API_KEY": "hello"})

    assert llm2.dict() == llm.dict()
    assert dumpd(llm2) == llm_obj
    assert isinstance(llm2, ChatOpenAI)

```

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/test_load.py`

This file contains 46 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.load import dumpd, dumps, load, loads`
- `langchain_openai import ChatOpenAI, OpenAI`

#### Functions

This file defines the following functions:

- `test_loads_openai_llm()`
- `test_load_openai_llm()`
- `test_loads_openai_chat()`
- `test_load_openai_chat()`

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/test_load.py](../../../../../libs/partners/openai/tests/unit_tests/test_load.py)
- **Keyword Index**: [test_load.py_kw.md](./test_load.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

