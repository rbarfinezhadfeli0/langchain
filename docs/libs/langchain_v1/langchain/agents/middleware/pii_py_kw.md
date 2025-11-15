# Keywords: libs/langchain_v1/langchain/agents/middleware/pii.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/pii.py`.

---

### Classs

#### `PIIMiddleware`

- **Type**: class
- **Description**: Detect and handle Personally Identifiable Information (PII) in conversations.

This middleware detects common PII types and applies configurable strategies
to handle them. It can detect emails, credit
- **Line**: 29
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/pii.py:29](../libs/langchain_v1/langchain/agents/middleware/pii_docs.md)
- **Methods**: `__init__`, `name`, `_process_content`, `before_model`, `after_model`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the PII detection middleware.

Args:
    pii_type: Type of PII to detect.

        Can be a built-in type (`email`, `credit_card`, `ip`, `mac_address`,
        `url`) or a custom type name.
- **Line**: 93
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/pii.py:93](../libs/langchain_v1/langchain/agents/middleware/pii_docs.md)
- **Arguments**: `self`, `pii_type`

#### `_process_content`

- **Type**: function
- **Description**: Apply the configured redaction rule to the provided content.
- **Line**: 152
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/pii.py:152](../libs/langchain_v1/langchain/agents/middleware/pii_docs.md)
- **Arguments**: `self`, `content`

#### `after_model`

- **Type**: function
- **Description**: Check AI messages for PII after model invocation.

Args:
    state: The current agent state.
    runtime: The langgraph runtime.

Returns:
    Updated state with PII handled according to strategy, or 
- **Line**: 276
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/pii.py:276](../libs/langchain_v1/langchain/agents/middleware/pii_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_model`

- **Type**: function
- **Description**: Check user messages and tool results for PII before model invocation.

Args:
    state: The current agent state.
    runtime: The langgraph runtime.

Returns:
    Updated state with PII handled accord
- **Line**: 161
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/pii.py:161](../libs/langchain_v1/langchain/agents/middleware/pii_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `name`

- **Type**: function
- **Description**: Name of the middleware.
- **Line**: 148
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/pii.py:148](../libs/langchain_v1/langchain/agents/middleware/pii_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.middleware._redaction.PIIDetectionError`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.PIIDetectionError

#### `langchain.agents.middleware._redaction.PIIMatch`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.PIIMatch

#### `langchain.agents.middleware._redaction.RedactionRule`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.RedactionRule

#### `langchain.agents.middleware._redaction.ResolvedRedactionRule`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.ResolvedRedactionRule

#### `langchain.agents.middleware._redaction.apply_strategy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.apply_strategy

#### `langchain.agents.middleware._redaction.detect_credit_card`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.detect_credit_card

#### `langchain.agents.middleware._redaction.detect_email`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.detect_email

#### `langchain.agents.middleware._redaction.detect_ip`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.detect_ip

#### `langchain.agents.middleware._redaction.detect_mac_address`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.detect_mac_address

#### `langchain.agents.middleware._redaction.detect_url`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._redaction.detect_url

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.types.hook_config`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.hook_config

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.AnyMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AnyMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Analytics`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Best`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Built`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Credit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Detect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Email`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `General`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Guide`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Identifiable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Identity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Information`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Luhn`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `PIIDetectionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `PIIMatch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `PYI051`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Partially`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Personally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Preserves`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Redact`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `RedactionRule`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Regex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Replace`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `ResolvedRedactionRule`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/pii.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
