# Keywords: libs/langchain_v1/langchain/agents/middleware/_execution.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/_execution.py`.

---

### Classs

#### `BaseExecutionPolicy`

- **Type**: class
- **Description**: Configuration contract for persistent shell sessions.

Concrete subclasses encapsulate how a shell process is launched and constrained.

Each policy documents its security guarantees and the operating
- **Line**: 55
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:55](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Methods**: `__post_init__`, `spawn`

#### `CodexSandboxExecutionPolicy`

- **Type**: class
- **Description**: Launch the shell through the Codex CLI sandbox.

Ideal when you have the Codex CLI installed and want the additional syscall and
filesystem restrictions provided by Anthropic's Seatbelt (macOS) or Lan
- **Line**: 195
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:195](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Methods**: `spawn`, `_build_command`, `_resolve_binary`, `_determine_platform`, `_format_override`

#### `DockerExecutionPolicy`

- **Type**: class
- **Description**: Run the shell inside a dedicated Docker container.

Choose this policy when commands originate from untrusted users or you require
strong isolation between sessions. By default the workspace is bind-m
- **Line**: 271
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:271](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Methods**: `__post_init__`, `spawn`, `_build_command`, `_should_mount_workspace`, `_resolve_binary`

#### `HostExecutionPolicy`

- **Type**: class
- **Description**: Run the shell directly on the host process.

This policy is best suited for trusted or single-tenant environments (CI jobs,
developer workstations, pre-sandboxed containers) where the agent must acces
- **Line**: 90
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:90](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Methods**: `__post_init__`, `spawn`, `_create_preexec_fn`, `_apply_post_spawn_limits`, `_can_use_prlimit`

### Functions

#### `__post_init__`

- **Type**: function
- **Description**: Function: __post_init__
- **Line**: 299
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:299](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `self`

#### `_apply_post_spawn_limits`

- **Type**: function
- **Description**: Function: _apply_post_spawn_limits
- **Line**: 163
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:163](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `self`, `process`

#### `_build_command`

- **Type**: function
- **Description**: Function: _build_command
- **Line**: 335
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:335](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `self`, `workspace`, `env`, `command`

#### `_can_use_prlimit`

- **Type**: function
- **Description**: Function: _can_use_prlimit
- **Line**: 186
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:186](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: 

#### `_configure`

- **Type**: function
- **Description**: Function: _configure
- **Line**: 150
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:150](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: 

#### `_create_preexec_fn`

- **Type**: function
- **Description**: Function: _create_preexec_fn
- **Line**: 146
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:146](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `self`

#### `_determine_platform`

- **Type**: function
- **Description**: Function: _determine_platform
- **Line**: 249
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:249](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `self`

#### `_format_override`

- **Type**: function
- **Description**: Function: _format_override
- **Line**: 263
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:263](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `value`

#### `_launch_subprocess`

- **Type**: function
- **Description**: Function: _launch_subprocess
- **Line**: 25
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:25](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `command`

#### `_resolve_binary`

- **Type**: function
- **Description**: Function: _resolve_binary
- **Line**: 373
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:373](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `self`

#### `_should_mount_workspace`

- **Type**: function
- **Description**: Function: _should_mount_workspace
- **Line**: 370
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/_execution.py:370](../libs/langchain_v1/langchain/agents/middleware/_execution_docs.md)
- **Arguments**: `workspace`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc`

- **Type**: import
- **Description**: Imported module or function: abc

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `dataclasses.dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.dataclass

#### `dataclasses.field`

- **Type**: import
- **Description**: Imported module or function: dataclasses.field

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

### Identifiers

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `AppArmor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Choose`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Codex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Commands`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Concrete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Configure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Docker`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Enforces`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Execution`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Ideal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Landlock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Launch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Linux`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `OSError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `PATH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `PIPE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `PLW1509`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `POSIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Popen`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `S603`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `SELinux`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Seatbelt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `_limits_requested`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py

#### `align`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/_execution.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
