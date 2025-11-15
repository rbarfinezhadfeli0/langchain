# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py`.

---

### Classs

#### `TestModelRequestOverride`

- **Type**: class
- **Description**: Test the ModelRequest.override() method.
- **Line**: 12
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:12](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Methods**: `test_override_single_attribute`, `test_override_multiple_attributes`, `test_override_messages`, `test_override_model_settings`, `test_override_with_none_value`, `test_override_preserves_identity_of_unchanged_objects`, `test_override_chaining`

#### `TestToolCallRequestOverride`

- **Type**: class
- **Description**: Test the ToolCallRequest.override() method.
- **Line**: 191
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:191](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Methods**: `test_override_tool_call`, `test_override_state`, `test_override_multiple_attributes`, `test_override_with_copy_pattern`, `test_override_preserves_identity`, `test_override_chaining`

### Functions

#### `another_tool`

- **Type**: function
- **Description**: Another test tool.
- **Line**: 258
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:258](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `y`

#### `test_override_chaining`

- **Type**: function
- **Description**: Test chaining multiple override calls.
- **Line**: 350
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:350](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_messages`

- **Type**: function
- **Description**: Test overriding messages list.
- **Line**: 68
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:68](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_model_settings`

- **Type**: function
- **Description**: Test overriding model_settings dict.
- **Line**: 92
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:92](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_multiple_attributes`

- **Type**: function
- **Description**: Test overriding multiple attributes at once.
- **Line**: 248
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:248](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_preserves_identity`

- **Type**: function
- **Description**: Test that unchanged attributes maintain object identity.
- **Line**: 324
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:324](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_preserves_identity_of_unchanged_objects`

- **Type**: function
- **Description**: Test that unchanged attributes maintain object identity.
- **Line**: 138
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:138](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_single_attribute`

- **Type**: function
- **Description**: Test overriding a single attribute.
- **Line**: 15
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:15](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_state`

- **Type**: function
- **Description**: Test overriding state.
- **Line**: 223
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:223](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_tool_call`

- **Type**: function
- **Description**: Test overriding tool_call dict.
- **Line**: 194
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:194](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_with_copy_pattern`

- **Type**: function
- **Description**: Test common pattern of copying and modifying tool_call.
- **Line**: 291
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:291](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_override_with_none_value`

- **Type**: function
- **Description**: Test overriding with None value.
- **Line**: 114
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:114](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `self`

#### `test_tool`

- **Type**: function
- **Description**: A test tool.
- **Line**: 355
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py:355](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides_docs.md)
- **Arguments**: `x`

### Imports

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ToolCallRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ToolCallRequest

#### `langchain_core.language_models.fake_chat_models.GenericFakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.fake_chat_models.GenericFakeChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Common`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Original`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Other`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Overridden`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `ToolCallRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Unchanged`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `auto`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `call_123`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `call_2`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `call_3`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `chaining`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `changed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `common`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `copy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `copying`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `fake_chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `final_request`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `identity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `immutability`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `instance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `iter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_overrides.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
