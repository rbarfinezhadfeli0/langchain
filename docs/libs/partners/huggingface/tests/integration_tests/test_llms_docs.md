# Documentation: test_llms.py

## File Metadata

- **Path**: `libs/partners/huggingface/tests/integration_tests/test_llms.py`
- **Type**: .py
- **Size**: 696 bytes
- **Lines**: 21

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

## Overview

This is a Python source file: `test_llms.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test streaming tokens from huggingface_pipeline.

## Detailed Analysis

### Functions

#### `test_huggingface_pipeline_streaming()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
