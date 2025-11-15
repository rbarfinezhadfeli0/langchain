# Keywords: libs/text-splitters/tests/unit_tests/test_html_security.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/tests/unit_tests/test_html_security.py`.

---

### Classs

#### `TestHTMLSectionSplitterSecurity`

- **Type**: class
- **Description**: Security tests for HTMLSectionSplitter to ensure XXE prevention.
- **Line**: 9
- **Reference**: [libs/text-splitters/tests/unit_tests/test_html_security.py:9](../libs/text-splitters/tests/unit_tests/test_html_security_docs.md)
- **Methods**: `test_xxe_entity_attack_blocked`, `test_xxe_document_function_blocked`, `test_secure_parser_configuration`, `test_no_network_access`, `test_dtd_processing_disabled`, `test_safe_default_xslt_usage`

### Functions

#### `test_dtd_processing_disabled`

- **Type**: function
- **Description**: Test that DTD processing is disabled.
- **Line**: 84
- **Reference**: [libs/text-splitters/tests/unit_tests/test_html_security.py:84](../libs/text-splitters/tests/unit_tests/test_html_security_docs.md)
- **Arguments**: `self`

#### `test_no_network_access`

- **Type**: function
- **Description**: Test that network access is blocked in parsers.
- **Line**: 61
- **Reference**: [libs/text-splitters/tests/unit_tests/test_html_security.py:61](../libs/text-splitters/tests/unit_tests/test_html_security_docs.md)
- **Arguments**: `self`

#### `test_safe_default_xslt_usage`

- **Type**: function
- **Description**: Test that the default XSLT file is used safely.
- **Line**: 110
- **Reference**: [libs/text-splitters/tests/unit_tests/test_html_security.py:110](../libs/text-splitters/tests/unit_tests/test_html_security_docs.md)
- **Arguments**: `self`

#### `test_secure_parser_configuration`

- **Type**: function
- **Description**: Test that parsers are configured with security settings.
- **Line**: 47
- **Reference**: [libs/text-splitters/tests/unit_tests/test_html_security.py:47](../libs/text-splitters/tests/unit_tests/test_html_security_docs.md)
- **Arguments**: `self`

#### `test_xxe_document_function_blocked`

- **Type**: function
- **Description**: Test that XSLT document() function attacks are blocked.
- **Line**: 29
- **Reference**: [libs/text-splitters/tests/unit_tests/test_html_security.py:29](../libs/text-splitters/tests/unit_tests/test_html_security_docs.md)
- **Arguments**: `self`

#### `test_xxe_entity_attack_blocked`

- **Type**: function
- **Description**: Test that external entity attacks are blocked.
- **Line**: 12
- **Reference**: [libs/text-splitters/tests/unit_tests/test_html_security.py:12](../libs/text-splitters/tests/unit_tests/test_html_security_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_text_splitters.html.HTMLSectionSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.html.HTMLSectionSplitter

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `Attack`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `DOCTYPE`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `ELEMENT`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `ENTITY`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Even`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `HTMLSectionSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Header`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Large`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `PCDATA`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `SYSTEM`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Security`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Since`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Small`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `XSLT`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `all_content`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `attack`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `attacker`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `attacks`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `attempts`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `blocked`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `body`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `configured`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `convert_possible_tags_to_header`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `converted`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `define`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `disabled`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `eliminated`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `entities`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `entity`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py

#### `expanded`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/tests/unit_tests/test_html_security.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
