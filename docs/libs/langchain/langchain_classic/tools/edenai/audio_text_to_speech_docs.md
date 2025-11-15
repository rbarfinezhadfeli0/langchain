# Documentation: audio_text_to_speech.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/edenai/audio_text_to_speech.py`
- **Type**: .py
- **Size**: 651 bytes
- **Lines**: 24

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import EdenAiTextToSpeechTool

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"EdenAiTextToSpeechTool": "langchain_community.tools"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "EdenAiTextToSpeechTool",
]

```

## Overview

This is a Python source file: `audio_text_to_speech.py`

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

Look for tests in `tests/` directories matching `test_audio_text_to_speech.py` or `libs_langchain_langchain_classic_tools_edenai_audio_text_to_speech_test.py`
