# File Documentation: libs/langchain/langchain_classic/chains/openai_functions/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/openai_functions/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,537 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/openai_functions/__init__.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/openai_functions/__init__.py`

This file contains 45 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.utils.function_calling import convert_to_openai_function`
- `langchain_classic.chains.openai_functions.base import (`
- `langchain_classic.chains.openai_functions.citation_fuzzy_match import (`
- `langchain_classic.chains.openai_functions.extraction import (`
- `langchain_classic.chains.openai_functions.qa_with_structure import (`
- `langchain_classic.chains.openai_functions.tagging import (`
- `langchain_classic.chains.structured_output.base import (`

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/openai_functions/__init__.py](../../../../../libs/langchain/langchain_classic/chains/openai_functions/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

