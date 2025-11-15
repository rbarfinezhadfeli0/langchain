# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py`.

---

### Classs

#### `TestBlockStrategy`

- **Type**: class
- **Description**: Test block strategy.
- **Line**: 321
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:321](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_block_raises_exception`, `test_block_with_multiple_matches`

#### `TestCreditCardDetection`

- **Type**: class
- **Description**: Test credit card detection with Luhn validation.
- **Line**: 58
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:58](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_detect_valid_credit_card`, `test_detect_credit_card_with_spaces`, `test_detect_credit_card_with_dashes`, `test_invalid_luhn_not_detected`, `test_no_credit_card`

#### `TestCustomDetector`

- **Type**: class
- **Description**: Test custom detector functionality.
- **Line**: 511
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:511](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_custom_regex_detector`, `test_custom_callable_detector`, `test_unknown_builtin_type_raises_error`, `test_custom_type_without_detector_raises_error`

#### `TestEmailDetection`

- **Type**: class
- **Description**: Test email detection.
- **Line**: 25
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:25](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_detect_valid_email`, `test_detect_multiple_emails`, `test_no_email`, `test_invalid_email_format`

#### `TestHashStrategy`

- **Type**: class
- **Description**: Test hash strategy.
- **Line**: 293
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:293](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_hash_email`, `test_hash_is_deterministic`

#### `TestIPDetection`

- **Type**: class
- **Description**: Test IP address detection.
- **Line**: 98
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:98](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_detect_valid_ipv4`, `test_detect_multiple_ips`, `test_invalid_ip_not_detected`, `test_version_number_not_detected`, `test_no_ip`

#### `TestMACAddressDetection`

- **Type**: class
- **Description**: Test MAC address detection.
- **Line**: 137
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:137](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_detect_mac_with_colons`, `test_detect_mac_with_dashes`, `test_detect_lowercase_mac`, `test_no_mac`, `test_partial_mac_not_detected`

#### `TestMaskStrategy`

- **Type**: class
- **Description**: Test mask strategy.
- **Line**: 255
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:255](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_mask_email`, `test_mask_credit_card`, `test_mask_ip`

#### `TestMultipleMiddleware`

- **Type**: class
- **Description**: Test using multiple PII middleware instances.
- **Line**: 565
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:565](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_sequential_application`, `test_multiple_pii_middleware_with_create_agent`, `test_custom_detector_for_multiple_types`

#### `TestPIIMiddlewareIntegration`

- **Type**: class
- **Description**: Test PIIMiddleware integration with agent.
- **Line**: 350
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:350](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_apply_to_input_only`, `test_apply_to_output_only`, `test_apply_to_both`, `test_no_pii_returns_none`, `test_empty_messages`, `test_apply_to_tool_results`, `test_apply_to_tool_results_mask_strategy`, `test_apply_to_tool_results_block_strategy`, `test_with_agent`

#### `TestRedactStrategy`

- **Type**: class
- **Description**: Test redact strategy.
- **Line**: 229
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:229](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_redact_email`, `test_redact_multiple_pii`

#### `TestURLDetection`

- **Type**: class
- **Description**: Test URL detection.
- **Line**: 173
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:173](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Methods**: `test_detect_http_url`, `test_detect_https_url`, `test_detect_www_url`, `test_detect_bare_domain_with_path`, `test_detect_multiple_urls`, `test_no_url`, `test_bare_domain_without_path_not_detected`

### Functions

#### `detect_custom`

- **Type**: function
- **Description**: Function: detect_custom
- **Line**: 530
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:530](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Arguments**: `content`

#### `detect_email_and_ip`

- **Type**: function
- **Description**: Function: detect_email_and_ip
- **Line**: 625
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py:625](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii_docs.md)
- **Arguments**: `content`

### Imports

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.pii.PIIDetectionError`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.pii.PIIDetectionError

#### `langchain.agents.middleware.pii.PIIMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.pii.PIIMiddleware

#### `langchain.agents.middleware.pii.detect_credit_card`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.pii.detect_credit_card

#### `langchain.agents.middleware.pii.detect_email`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.pii.detect_email

#### `langchain.agents.middleware.pii.detect_ip`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.pii.detect_ip

#### `langchain.agents.middleware.pii.detect_mac_address`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.pii.detect_mac_address

#### `langchain.agents.middleware.pii.detect_url`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.pii.detect_url

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `CONFIDENTIAL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Card`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Connect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Contact`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Detection`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Email`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Emails`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Integration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `John`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Last`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Luhn`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Mastercard`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `PIIDetectionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `PIIMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Partial`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Same`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Server`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Simulate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Strategy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Thanks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Then`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `URLs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Unknown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py

#### `Valid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_pii.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
