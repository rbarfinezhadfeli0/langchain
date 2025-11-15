# Documentation: closest_airport.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/amadeus/closest_airport.py`
- **Type**: .py
- **Size**: 859 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.amadeus.closest_airport import (
        AmadeusClosestAirport,
        ClosestAirportSchema,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "ClosestAirportSchema": "langchain_community.tools.amadeus.closest_airport",
    "AmadeusClosestAirport": "langchain_community.tools.amadeus.closest_airport",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AmadeusClosestAirport",
    "ClosestAirportSchema",
]

```

## Overview

This is a Python source file: `closest_airport.py`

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

Look for tests in `tests/` directories matching `test_closest_airport.py` or `libs_langchain_langchain_classic_tools_amadeus_closest_airport_test.py`
