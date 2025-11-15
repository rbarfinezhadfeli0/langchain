# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/openai_functions/__init__.py`
- **Type**: .py
- **Size**: 1537 bytes
- **Lines**: 45

## Original Source

```py
from langchain_core.utils.function_calling import convert_to_openai_function

from langchain_classic.chains.openai_functions.base import (
    create_openai_fn_chain,
    create_structured_output_chain,
)
from langchain_classic.chains.openai_functions.citation_fuzzy_match import (
    create_citation_fuzzy_match_chain,
    create_citation_fuzzy_match_runnable,
)
from langchain_classic.chains.openai_functions.extraction import (
    create_extraction_chain,
    create_extraction_chain_pydantic,
)
from langchain_classic.chains.openai_functions.qa_with_structure import (
    create_qa_with_sources_chain,
    create_qa_with_structure_chain,
)
from langchain_classic.chains.openai_functions.tagging import (
    create_tagging_chain,
    create_tagging_chain_pydantic,
)
from langchain_classic.chains.structured_output.base import (
    create_openai_fn_runnable,
    create_structured_output_runnable,
    get_openai_output_parser,
)

__all__ = [
    "convert_to_openai_function",
    "create_citation_fuzzy_match_chain",
    "create_citation_fuzzy_match_runnable",
    "create_extraction_chain",
    "create_extraction_chain_pydantic",
    "create_openai_fn_chain",
    "create_openai_fn_runnable",  # backwards compatibility
    "create_qa_with_sources_chain",
    "create_qa_with_structure_chain",
    "create_structured_output_chain",
    "create_structured_output_runnable",  # backwards compatibility
    "create_tagging_chain",
    "create_tagging_chain_pydantic",
    "get_openai_output_parser",  # backwards compatibility
]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_chains_openai_functions___init___test.py`
