# Documentation: loading.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/loading.py`
- **Type**: .py
- **Size**: 696 bytes
- **Lines**: 23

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

## Overview

This is a Python source file: `loading.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Load an output parser.

    Args:
        config: config dict

    Returns:
        config dict with output parser loaded

## Detailed Analysis

### Functions

#### `load_output_parser(config: dict)`
- Returns: `dict`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_loading.py` or `libs_langchain_langchain_classic_output_parsers_loading_test.py`
