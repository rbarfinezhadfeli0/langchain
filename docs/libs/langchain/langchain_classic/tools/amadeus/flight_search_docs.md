# Documentation: flight_search.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/amadeus/flight_search.py`
- **Type**: .py
- **Size**: 841 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.amadeus.flight_search import (
        AmadeusFlightSearch,
        FlightSearchSchema,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "FlightSearchSchema": "langchain_community.tools.amadeus.flight_search",
    "AmadeusFlightSearch": "langchain_community.tools.amadeus.flight_search",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AmadeusFlightSearch",
    "FlightSearchSchema",
]

```

## Overview

This is a Python source file: `flight_search.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Look up attributes dynamically.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_flight_search.py` or `libs_langchain_langchain_classic_tools_amadeus_flight_search_test.py`
