# File Documentation: libs/langchain/langchain_classic/output_parsers/loading.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/loading.py`
- **Filename**: `loading.py`
- **Extension**: `.py`
- **Size**: 696 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/output_parsers/loading.py`.

## Original Source

```py
from langchain_classic.output_parsers.regex import RegexParser


def load_output_parser(config: dict) -> dict:
    """Load an output parser.

    Args:
        config: config dict

    Returns:
        config dict with output parser loaded
    """
    if "output_parsers" in config and config["output_parsers"] is not None:
        _config = config["output_parsers"]
        output_parser_type = _config["_type"]
        if output_parser_type == "regex_parser":
            output_parser = RegexParser(**_config)
        else:
            msg = f"Unsupported output parser {output_parser_type}"
            raise ValueError(msg)
        config["output_parsers"] = output_parser
    return config

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/output_parsers/loading.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.output_parsers.regex import RegexParser`

#### Functions

This file defines the following functions:

- `load_output_parser(config: dict)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/output_parsers/loading.py](../../../../libs/langchain/langchain_classic/output_parsers/loading.py)
- **Keyword Index**: [loading.py_kw.md](./loading.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

