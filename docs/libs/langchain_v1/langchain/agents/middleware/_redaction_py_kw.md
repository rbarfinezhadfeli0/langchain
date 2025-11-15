# Keywords: libs/langchain_v1/langchain/agents/middleware/_redaction.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/_redaction.py`.

---

### Classs

#### `PIIDetectionError`

- **Type**: class
- **Description**: Raised when configured to block on detected sensitive values.
- **Line**: 28
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:28](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Methods**: `__init__`

#### `PIIMatch`

- **Type**: class
- **Description**: Represents an individual match of sensitive data.
- **Line**: 19
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:19](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Methods**: 

#### `RedactionRule`

- **Type**: class
- **Description**: Configuration for handling a single PII type.
- **Line**: 305
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:305](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Methods**: `resolve`

#### `ResolvedRedactionRule`

- **Type**: class
- **Description**: Resolved redaction rule ready for execution.
- **Line**: 323
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:323](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Methods**: `apply`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the exception with match context.

Args:
    pii_type: Name of the detected sensitive type.
    matches: All matches that were detected for that type.
- **Line**: 31
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:31](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `self`, `pii_type`, `matches`

#### `_apply_hash_strategy`

- **Type**: function
- **Description**: Function: _apply_hash_strategy
- **Line**: 247
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:247](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`, `matches`

#### `_apply_mask_strategy`

- **Type**: function
- **Description**: Function: _apply_mask_strategy
- **Line**: 208
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:208](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`, `matches`

#### `_apply_redact_strategy`

- **Type**: function
- **Description**: Function: _apply_redact_strategy
- **Line**: 200
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:200](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`, `matches`

#### `_passes_luhn`

- **Type**: function
- **Description**: Validate credit card number using the Luhn checksum.
- **Line**: 183
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:183](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `card_number`

#### `apply`

- **Type**: function
- **Description**: Apply this rule to content, returning new content and matches.
- **Line**: 330
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:330](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `self`, `content`

#### `apply_strategy`

- **Type**: function
- **Description**: Apply the configured strategy to matches within content.
- **Line**: 256
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:256](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`, `matches`, `strategy`

#### `detect_credit_card`

- **Type**: function
- **Description**: Detect credit card numbers in content using Luhn validation.
- **Line**: 63
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:63](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`

#### `detect_email`

- **Type**: function
- **Description**: Detect email addresses in content.
- **Line**: 49
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:49](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`

#### `detect_ip`

- **Type**: function
- **Description**: Detect IPv4 or IPv6 addresses in content.
- **Line**: 83
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:83](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`

#### `detect_mac_address`

- **Type**: function
- **Description**: Detect MAC addresses in content.
- **Line**: 106
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:106](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`

#### `detect_url`

- **Type**: function
- **Description**: Detect URLs in content using regex and stdlib validation.
- **Line**: 120
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:120](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`

#### `regex_detector`

- **Type**: function
- **Description**: Function: regex_detector
- **Line**: 289
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:289](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `content`

#### `resolve`

- **Type**: function
- **Description**: Resolve runtime detector and return an immutable rule.
- **Line**: 312
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:312](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `self`

#### `resolve_detector`

- **Type**: function
- **Description**: Return a callable detector for the given configuration.
- **Line**: 276
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_redaction.py:276](../libs/langchain_v1/langchain/agents/middleware/_redaction_docs.md)
- **Arguments**: `pii_type`, `detector`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `dataclasses.dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.dataclass

#### `hashlib`

- **Type**: import
- **Description**: Imported module or function: hashlib

#### `ipaddress`

- **Type**: import
- **Description**: Imported module or function: ipaddress

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

### Identifiers

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Detect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Detected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Detector`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `IPv4`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `IPv6`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Luhn`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `More`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Pattern`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Raised`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `RedactionStrategy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Registry`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Represents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Resolve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Resolved`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Shared`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Skip`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Supported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `URLs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Unknown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `_hash`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `addresses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `bare_pattern`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_redaction.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
