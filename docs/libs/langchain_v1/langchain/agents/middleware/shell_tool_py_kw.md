# Keywords: libs/langchain_v1/langchain/agents/middleware/shell_tool.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/shell_tool.py`.

---

### Classs

#### `CommandExecutionResult`

- **Type**: class
- **Description**: Structured result from command execution.
- **Line**: 102
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:102](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Methods**: 

#### `ShellSession`

- **Type**: class
- **Description**: Persistent shell session that supports sequential command execution.
- **Line**: 114
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:114](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Methods**: `__init__`, `start`, `restart`, `stop`, `execute`, `_collect_output`, `_kill_process`, `_enqueue_stream`, `_drain_queue`, `_safe_int`

#### `ShellToolMiddleware`

- **Type**: class
- **Description**: Middleware that registers a persistent shell tool for agents.

The middleware exposes a single long-lived shell session. Use the execution policy
to match your deployment's security posture:

* `HostE
- **Line**: 360
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:360](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Methods**: `__init__`, `_normalize_commands`, `_normalize_shell_command`, `_normalize_env`, `before_agent`, `after_agent`, `_get_or_create_resources`, `_create_resources`, `_run_startup_commands`, `_run_shutdown_commands`

#### `ShellToolState`

- **Type**: class
- **Description**: Agent state extension for tracking shell session resources.
- **Line**: 93
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:93](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Methods**: 

#### `_SessionResources`

- **Type**: class
- **Description**: Container for per-run shell resources.
- **Line**: 75
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:75](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Methods**: `__post_init__`

#### `_ShellToolInput`

- **Type**: class
- **Description**: Input schema for the persistent shell tool.
- **Line**: 333
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:333](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Methods**: `validate_payload`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the middleware.

Args:
    workspace_root: Base directory for the shell session.

        If omitted, a temporary directory is created when the agent starts and
        removed when it ends
- **Line**: 379
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:379](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `workspace_root`

#### `__post_init__`

- **Type**: function
- **Description**: Function: __post_init__
- **Line**: 83
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:83](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`

#### `_apply_redactions`

- **Type**: function
- **Description**: Apply configured redaction rules to command output.
- **Line**: 592
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:592](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `content`

#### `_cleanup_resources`

- **Type**: function
- **Description**: Function: _cleanup_resources
- **Line**: 64
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:64](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `session`, `tempdir`, `timeout`

#### `_collect_output`

- **Type**: function
- **Description**: Function: _collect_output
- **Line**: 220
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:220](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `marker`, `deadline`, `timeout`

#### `_create_resources`

- **Type**: function
- **Description**: Function: _create_resources
- **Line**: 537
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:537](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`

#### `_drain_queue`

- **Type**: function
- **Description**: Function: _drain_queue
- **Line**: 319
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:319](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`

#### `_enqueue_stream`

- **Type**: function
- **Description**: Function: _enqueue_stream
- **Line**: 314
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:314](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `stream`, `label`

#### `_format_tool_message`

- **Type**: function
- **Description**: Function: _format_tool_message
- **Line**: 697
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:697](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `content`, `tool_call_id`

#### `_get_or_create_resources`

- **Type**: function
- **Description**: Get existing resources from state or create new ones if they don't exist.

This method enables resumability by checking if resources already exist in the state
(e.g., after an interrupt), and only cre
- **Line**: 516
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:516](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `state`

#### `_kill_process`

- **Type**: function
- **Description**: Function: _kill_process
- **Line**: 303
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:303](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`

#### `_normalize_commands`

- **Type**: function
- **Description**: Function: _normalize_commands
- **Line**: 459
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:459](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `commands`

#### `_normalize_env`

- **Type**: function
- **Description**: Function: _normalize_env
- **Line**: 481
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:481](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `env`

#### `_normalize_shell_command`

- **Type**: function
- **Description**: Function: _normalize_shell_command
- **Line**: 469
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:469](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `shell_command`

#### `_run_shell_tool`

- **Type**: function
- **Description**: Function: _run_shell_tool
- **Line**: 602
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:602](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `resources`, `payload`

#### `_run_shutdown_commands`

- **Type**: function
- **Description**: Function: _run_shutdown_commands
- **Line**: 575
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:575](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `session`

#### `_run_startup_commands`

- **Type**: function
- **Description**: Function: _run_startup_commands
- **Line**: 566
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:566](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `session`

#### `_safe_int`

- **Type**: function
- **Description**: Function: _safe_int
- **Line**: 327
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:327](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `value`

#### `after_agent`

- **Type**: function
- **Description**: Run shutdown commands and release resources when an agent completes.
- **Line**: 501
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:501](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_agent`

- **Type**: function
- **Description**: Start the shell session and run startup commands.
- **Line**: 492
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/shell_tool.py:492](../libs/langchain_v1/langchain/agents/middleware/shell_tool_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

### Identifiers

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `BaseExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Blocking`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `BrokenPipeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Codex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `CodexSandboxExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Container`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Docker`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `DockerExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Empty`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Environment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Executing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Execution`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `HostExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Included`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `LOGGER`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `OSError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/shell_tool.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
