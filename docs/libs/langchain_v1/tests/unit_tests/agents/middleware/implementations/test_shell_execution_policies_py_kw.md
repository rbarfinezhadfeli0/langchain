# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py`.

---

### Classs

#### `Custom`

- **Type**: class
- **Description**: Class definition: Custom
- **Line**: 260
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:260](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Methods**: `__str__`

#### `DummyProcess`

- **Type**: class
- **Description**: Class definition: DummyProcess
- **Line**: 380
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:380](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Methods**: 

#### `_BaseResource`

- **Type**: class
- **Description**: Class definition: _BaseResource
- **Line**: 26
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:26](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Methods**: `__init__`, `setrlimit`

#### `_Resource`

- **Type**: class
- **Description**: Class definition: _Resource
- **Line**: 48
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:48](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 33
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:33](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `self`

#### `__str__`

- **Type**: function
- **Description**: Function: __str__
- **Line**: 261
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:261](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `self`

#### `_make_resource`

- **Type**: function
- **Description**: Create a fake ``resource`` module for testing.
- **Line**: 19
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:19](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: 

#### `fake_launch`

- **Type**: function
- **Description**: Function: fake_launch
- **Line**: 383
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:383](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `command`

#### `prlimit`

- **Type**: function
- **Description**: Function: prlimit
- **Line**: 43
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:43](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `self`, `pid`, `resource_name`, `limits`

#### `setrlimit`

- **Type**: function
- **Description**: Function: setrlimit
- **Line**: 37
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:37](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `self`, `resource_name`, `limits`

#### `test_codex_policy_auto_platform_failure`

- **Type**: function
- **Description**: Function: test_codex_policy_auto_platform_failure
- **Line**: 249
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:249](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`

#### `test_codex_policy_auto_platform_linux`

- **Type**: function
- **Description**: Function: test_codex_policy_auto_platform_linux
- **Line**: 230
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:230](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`

#### `test_codex_policy_auto_platform_macos`

- **Type**: function
- **Description**: Function: test_codex_policy_auto_platform_macos
- **Line**: 236
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:236](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`

#### `test_codex_policy_formats_override_values`

- **Type**: function
- **Description**: Function: test_codex_policy_formats_override_values
- **Line**: 256
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:256](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: 

#### `test_codex_policy_resolve_missing_binary`

- **Type**: function
- **Description**: Function: test_codex_policy_resolve_missing_binary
- **Line**: 242
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:242](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`

#### `test_codex_policy_sorts_config_overrides`

- **Type**: function
- **Description**: Function: test_codex_policy_sorts_config_overrides
- **Line**: 267
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:267](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`

#### `test_codex_policy_spawns_codex_cli`

- **Type**: function
- **Description**: Function: test_codex_policy_spawns_codex_cli
- **Line**: 192
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:192](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_docker_policy_read_only_and_user`

- **Type**: function
- **Description**: Function: test_docker_policy_read_only_and_user
- **Line**: 375
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:375](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_docker_policy_rejects_cpu_limit`

- **Type**: function
- **Description**: Function: test_docker_policy_rejects_cpu_limit
- **Line**: 322
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:322](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: 

#### `test_docker_policy_resolve_missing_binary`

- **Type**: function
- **Description**: Function: test_docker_policy_resolve_missing_binary
- **Line**: 400
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:400](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`

#### `test_docker_policy_skips_mount_for_temp_workspace`

- **Type**: function
- **Description**: Function: test_docker_policy_skips_mount_for_temp_workspace
- **Line**: 332
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:332](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_docker_policy_spawns_docker_run`

- **Type**: function
- **Description**: Function: test_docker_policy_spawns_docker_run
- **Line**: 283
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:283](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_docker_policy_validates_cpus`

- **Type**: function
- **Description**: Function: test_docker_policy_validates_cpus
- **Line**: 365
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:365](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: 

#### `test_docker_policy_validates_memory`

- **Type**: function
- **Description**: Function: test_docker_policy_validates_memory
- **Line**: 327
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:327](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: 

#### `test_docker_policy_validates_user`

- **Type**: function
- **Description**: Function: test_docker_policy_validates_user
- **Line**: 370
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:370](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: 

#### `test_host_policy_applies_prlimit`

- **Type**: function
- **Description**: Function: test_host_policy_applies_prlimit
- **Line**: 71
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:71](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_host_policy_falls_back_to_rlimit_data`

- **Type**: function
- **Description**: Function: test_host_policy_falls_back_to_rlimit_data
- **Line**: 163
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:163](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_host_policy_requires_resource_for_limits`

- **Type**: function
- **Description**: Function: test_host_policy_requires_resource_for_limits
- **Line**: 65
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:65](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`

#### `test_host_policy_respects_process_group_flag`

- **Type**: function
- **Description**: Function: test_host_policy_respects_process_group_flag
- **Line**: 138
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:138](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_host_policy_uses_preexec_on_macos`

- **Type**: function
- **Description**: Function: test_host_policy_uses_preexec_on_macos
- **Line**: 105
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:105](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: `monkeypatch`, `tmp_path`

#### `test_host_policy_validations`

- **Type**: function
- **Description**: Function: test_host_policy_validations
- **Line**: 54
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py:54](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain.agents.middleware._execution`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware._execution

#### `langchain.agents.middleware.shell_tool.CodexSandboxExecutionPolicy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.CodexSandboxExecutionPolicy

#### `langchain.agents.middleware.shell_tool.DockerExecutionPolicy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.DockerExecutionPolicy

#### `langchain.agents.middleware.shell_tool.HostExecutionPolicy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.HostExecutionPolicy

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `shutil`

- **Type**: import
- **Description**: Imported module or function: shutil

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `ANN001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `CodexSandboxExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `DockerExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `HostExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `MonkeyPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `PATH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `_build_command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `_determine_platform`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `_execution`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `_format_override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `_launch_subprocess`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `_resolve_binary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `auto`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `bash`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `binary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `captured`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `codex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `config_overrides`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `cpu_time_seconds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `cpus`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `create_process_group`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `darwin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `disk`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `docker`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `echo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `enumerate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `environ`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
