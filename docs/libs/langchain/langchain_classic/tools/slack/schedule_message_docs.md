# Documentation: schedule_message.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/slack/schedule_message.py`
- **Type**: .py
- **Size**: 849 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import SlackScheduleMessage
    from langchain_community.tools.slack.schedule_message import ScheduleMessageSchema

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "ScheduleMessageSchema": "langchain_community.tools.slack.schedule_message",
    "SlackScheduleMessage": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "ScheduleMessageSchema",
    "SlackScheduleMessage",
]

```

## Overview

This is a Python source file: `schedule_message.py`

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

Look for tests in `tests/` directories matching `test_schedule_message.py` or `libs_langchain_langchain_classic_tools_slack_schedule_message_test.py`
