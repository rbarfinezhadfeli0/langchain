# File Documentation: libs/core/tests/unit_tests/prompts/test_dict.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/prompts/test_dict.py`
- **Filename**: `test_dict.py`
- **Extension**: `.py`
- **Size**: 1,097 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/prompts/test_dict.py`.

## Original Source

```py
from langchain_core.load import load
from langchain_core.prompts.dict import DictPromptTemplate


def test__dict_message_prompt_template_fstring() -> None:
    template = {
        "type": "text",
        "text": "{text1}",
        "cache_control": {"type": "{cache_type}"},
    }
    prompt = DictPromptTemplate(template=template, template_format="f-string")
    expected = {
        "type": "text",
        "text": "important message",
        "cache_control": {"type": "ephemeral"},
    }
    actual = prompt.format(text1="important message", cache_type="ephemeral")
    assert actual == expected


def test_deserialize_legacy() -> None:
    ser = {
        "type": "constructor",
        "lc": 1,
        "id": ["langchain_core", "prompts", "message", "_DictMessagePromptTemplate"],
        "kwargs": {
            "template_format": "f-string",
            "template": {"type": "audio", "audio": "{audio_data}"},
        },
    }
    expected = DictPromptTemplate(
        template={"type": "audio", "audio": "{audio_data}"}, template_format="f-string"
    )
    assert load(ser) == expected

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/prompts/test_dict.py`

This file contains 35 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.load import load`
- `langchain_core.prompts.dict import DictPromptTemplate`

#### Functions

This file defines the following functions:

- `test__dict_message_prompt_template_fstring()`
- `test_deserialize_legacy()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/prompts/test_dict.py](../../../../../libs/core/tests/unit_tests/prompts/test_dict.py)
- **Keyword Index**: [test_dict.py_kw.md](./test_dict.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

