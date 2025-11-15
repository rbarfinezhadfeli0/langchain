# File Documentation: libs/partners/huggingface/tests/integration_tests/test_llms.py

## File Metadata

- **Path**: `libs/partners/huggingface/tests/integration_tests/test_llms.py`
- **Filename**: `test_llms.py`
- **Extension**: `.py`
- **Size**: 696 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/huggingface/tests/integration_tests/test_llms.py`.

## Original Source

```py
from collections.abc import Generator

from langchain_huggingface.llms import HuggingFacePipeline


def test_huggingface_pipeline_streaming() -> None:
    """Test streaming tokens from huggingface_pipeline."""
    llm = HuggingFacePipeline.from_model_id(
        model_id="openai-community/gpt2",
        task="text-generation",
        pipeline_kwargs={"max_new_tokens": 10},
    )
    generator = llm.stream("Q: How do you say 'hello' in German? A:'", stop=["."])
    stream_results_string = ""
    assert isinstance(generator, Generator)

    for chunk in generator:
        assert isinstance(chunk, str)
        stream_results_string = chunk
    assert len(stream_results_string.strip()) > 0

```

## High-Level Overview

**File**: `libs/partners/huggingface/tests/integration_tests/test_llms.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Generator`
- `langchain_huggingface.llms import HuggingFacePipeline`

#### Functions

This file defines the following functions:

- `test_huggingface_pipeline_streaming()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/huggingface/tests/integration_tests/test_llms.py](../../../../../libs/partners/huggingface/tests/integration_tests/test_llms.py)
- **Keyword Index**: [test_llms.py_kw.md](./test_llms.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

