# Documentation: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py

## File Metadata
- **Path**: `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py`
- **Type**: .py
- **Size**: 13316 bytes (13.00 KB)
- **Lines**: 405
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

import os
import shutil
from pathlib import Path
from typing import Any

import pytest

from langchain.agents.middleware.shell_tool import (
    HostExecutionPolicy,
    CodexSandboxExecutionPolicy,
    DockerExecutionPolicy,
)

from langchain.agents.middleware import _execution


def _make_resource(
    *,
    with_prlimit: bool,
    has_rlimit_as: bool = True,
) -> Any:
    """Create a fake ``resource`` module for testing."""

    class _BaseResource:
        RLIMIT_CPU = 0
        RLIMIT_DATA = 2

        if has_rlimit_as:
            RLIMIT_AS = 1

        def __init__(self) -> None:
            self.prlimit_calls: list[tuple[int, int, tuple[int, int]]] = []
            self.setrlimit_calls: list[tuple[int, tuple[int, int]]] = []

        def setrlimit(self, resource_name: int, limits: tuple[int, int]) -> None:
            self.setrlimit_calls.append((resource_name, limits))

    if with_prlimit:

        class _Resource(_BaseResource):
            def prlimit(self, pid: int, resource_name: int, limits: tuple[int, int]) -> None:
                self.prlimit_calls.append((pid, resource_name, limits))

    else:

        class _Resource(_BaseResource):
            pass

    return _Resource()


def test_host_policy_validations() -> None:
    with pytest.raises(ValueError):
        HostExecutionPolicy(max_output_lines=0)

    with pytest.raises(ValueError):
        HostExecutionPolicy(cpu_time_seconds=0)

    with pytest.raises(ValueError):
        HostExecutionPolicy(memory_bytes=-1)


def test_host_policy_requires_resource_for_limits(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_execution, "resource", None, raising=False)
    with pytest.raises(RuntimeError):
        HostExecutionPolicy(cpu_time_seconds=1)


def test_host_policy_applies_prlimit(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake_resource = _make_resource(with_prlimit=True)
    monkeypatch.setattr(_execution, "resource", fake_resource, raising=False)
    monkeypatch.setattr(_execution.sys, "platform", "linux")

    recorded: dict[str, Any] = {}

    class DummyProcess:
        pid = 1234

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        recorded["command"] = list(command)
        recorded["env"] = dict(env)
        recorded["cwd"] = cwd
        recorded["preexec_fn"] = preexec_fn
        recorded["start_new_session"] = start_new_session
        return DummyProcess()

    monkeypatch.setattr(_execution, "_launch_subprocess", fake_launch)

    policy = HostExecutionPolicy(cpu_time_seconds=2, memory_bytes=4096)
    env = {"PATH": os.environ.get("PATH", ""), "VAR": "1"}
    process = policy.spawn(workspace=tmp_path, env=env, command=("/bin/sh",))

    assert process is not None
    assert recorded["preexec_fn"] is None
    assert recorded["start_new_session"] is True
    assert fake_resource.prlimit_calls == [
        (1234, fake_resource.RLIMIT_CPU, (2, 2)),
        (1234, fake_resource.RLIMIT_AS, (4096, 4096)),
    ]
    assert fake_resource.setrlimit_calls == []


def test_host_policy_uses_preexec_on_macos(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake_resource = _make_resource(with_prlimit=False)
    monkeypatch.setattr(_execution, "resource", fake_resource, raising=False)
    monkeypatch.setattr(_execution.sys, "platform", "darwin")

    captured: dict[str, Any] = {}

    class DummyProcess:
        pid = 4321

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        captured["preexec_fn"] = preexec_fn
        captured["start_new_session"] = start_new_session
        return DummyProcess()

    monkeypatch.setattr(_execution, "_launch_subprocess", fake_launch)

    policy = HostExecutionPolicy(cpu_time_seconds=5, memory_bytes=8192)
    env = {"PATH": os.environ.get("PATH", "")}
    policy.spawn(workspace=tmp_path, env=env, command=("/bin/sh",))

    preexec_fn = captured["preexec_fn"]
    assert callable(preexec_fn)
    assert captured["start_new_session"] is True

    preexec_fn()
    # macOS fallback should use setrlimit
    assert fake_resource.setrlimit_calls == [
        (fake_resource.RLIMIT_CPU, (5, 5)),
        (fake_resource.RLIMIT_AS, (8192, 8192)),
    ]


def test_host_policy_respects_process_group_flag(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake_resource = _make_resource(with_prlimit=True)
    monkeypatch.setattr(_execution, "resource", fake_resource, raising=False)
    monkeypatch.setattr(_execution.sys, "platform", "linux")

    recorded: dict[str, Any] = {}

    class DummyProcess:
        pid = 1111

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        recorded["start_new_session"] = start_new_session
        return DummyProcess()

    monkeypatch.setattr(_execution, "_launch_subprocess", fake_launch)

    policy = HostExecutionPolicy(create_process_group=False)
    env = {"PATH": os.environ.get("PATH", "")}
    policy.spawn(workspace=tmp_path, env=env, command=("/bin/sh",))

    assert recorded["start_new_session"] is False


def test_host_policy_falls_back_to_rlimit_data(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake_resource = _make_resource(with_prlimit=True, has_rlimit_as=False)
    monkeypatch.setattr(_execution, "resource", fake_resource, raising=False)
    monkeypatch.setattr(_execution.sys, "platform", "linux")

    class DummyProcess:
        pid = 2222

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        return DummyProcess()

    monkeypatch.setattr(_execution, "_launch_subprocess", fake_launch)

    policy = HostExecutionPolicy(cpu_time_seconds=7, memory_bytes=2048)
    env = {"PATH": os.environ.get("PATH", "")}
    policy.spawn(workspace=tmp_path, env=env, command=("/bin/sh",))

    assert fake_resource.prlimit_calls == [
        (2222, fake_resource.RLIMIT_CPU, (7, 7)),
        (2222, fake_resource.RLIMIT_DATA, (2048, 2048)),
    ]


@pytest.mark.skipif(
    shutil.which("codex") is None,
    reason="codex CLI not available on PATH",
)
def test_codex_policy_spawns_codex_cli(monkeypatch, tmp_path: Path) -> None:
    recorded: dict[str, list[str]] = {}

    class DummyProcess:
        pass

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        recorded["command"] = list(command)
        assert cwd == tmp_path
        assert env["TEST_VAR"] == "1"
        assert preexec_fn is None
        assert not start_new_session
        return DummyProcess()

    monkeypatch.setattr(
        "langchain.agents.middleware._execution._launch_subprocess",
        fake_launch,
    )
    policy = CodexSandboxExecutionPolicy(
        platform="linux",
        config_overrides={"sandbox_permissions": ["disk-full-read-access"]},
    )

    env = {"TEST_VAR": "1"}
    policy.spawn(workspace=tmp_path, env=env, command=("/bin/bash",))

    expected = [
        shutil.which("codex"),
        "sandbox",
        "linux",
        "-c",
        'sandbox_permissions=["disk-full-read-access"]',
        "--",
        "/bin/bash",
    ]
    assert recorded["command"] == expected


def test_codex_policy_auto_platform_linux(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_execution.sys, "platform", "linux")
    policy = CodexSandboxExecutionPolicy(platform="auto")
    assert policy._determine_platform() == "linux"


def test_codex_policy_auto_platform_macos(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_execution.sys, "platform", "darwin")
    policy = CodexSandboxExecutionPolicy(platform="auto")
    assert policy._determine_platform() == "macos"


def test_codex_policy_resolve_missing_binary(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_execution.shutil, "which", lambda _: None)
    policy = CodexSandboxExecutionPolicy(binary="codex")
    with pytest.raises(RuntimeError):
        policy._resolve_binary()


def test_codex_policy_auto_platform_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_execution.sys, "platform", "win32")
    policy = CodexSandboxExecutionPolicy(platform="auto")
    with pytest.raises(RuntimeError):
        policy._determine_platform()


def test_codex_policy_formats_override_values() -> None:
    policy = CodexSandboxExecutionPolicy()
    assert policy._format_override({"a": 1}) == '{"a": 1}'

    class Custom:
        def __str__(self) -> str:
            return "custom"

    assert policy._format_override(Custom()) == "custom"


def test_codex_policy_sorts_config_overrides(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_execution.shutil, "which", lambda _: "/usr/bin/codex")
    policy = CodexSandboxExecutionPolicy(
        config_overrides={"b": 2, "a": 1},
        platform="linux",
    )
    command = policy._build_command(("echo",))
    indices = [i for i, part in enumerate(command) if part == "-c"]
    override_values = [command[i + 1] for i in indices]
    assert override_values == ["a=1", "b=2"]


@pytest.mark.skipif(
    shutil.which("docker") is None,
    reason="docker CLI not available on PATH",
)
def test_docker_policy_spawns_docker_run(monkeypatch, tmp_path: Path) -> None:
    recorded: dict[str, list[str]] = {}

    class DummyProcess:
        pass

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        recorded["command"] = list(command)
        assert cwd == tmp_path
        assert "PATH" in env  # host environment should retain system PATH
        assert not start_new_session
        return DummyProcess()

    monkeypatch.setattr(
        "langchain.agents.middleware._execution._launch_subprocess",
        fake_launch,
    )
    policy = DockerExecutionPolicy(
        image="ubuntu:22.04",
        memory_bytes=4096,
        extra_run_args=("--ipc", "host"),
    )

    env = {"PATH": "/bin"}
    policy.spawn(workspace=tmp_path, env=env, command=("/bin/bash",))

    command = recorded["command"]
    assert command[0] == shutil.which("docker")
    assert command[1:4] == ["run", "-i", "--rm"]
    assert "--memory" in command
    assert "4096" in command
    assert "-v" in command and any(str(tmp_path) in part for part in command)
    assert "-w" in command
    w_index = command.index("-w")
    assert command[w_index + 1] == str(tmp_path)
    assert "-e" in command and "PATH=/bin" in command
    assert command[-2:] == ["ubuntu:22.04", "/bin/bash"]


def test_docker_policy_rejects_cpu_limit() -> None:
    with pytest.raises(RuntimeError):
        DockerExecutionPolicy(cpu_time_seconds=1)


def test_docker_policy_validates_memory() -> None:
    with pytest.raises(ValueError):
        DockerExecutionPolicy(memory_bytes=0)


def test_docker_policy_skips_mount_for_temp_workspace(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(_execution.shutil, "which", lambda _: "/usr/bin/docker")

    recorded: dict[str, list[str]] = {}

    class DummyProcess:
        pass

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        recorded["command"] = list(command)
        assert cwd == workspace
        return DummyProcess()

    monkeypatch.setattr(_execution, "_launch_subprocess", fake_launch)

    workspace = tmp_path / f"{_execution.SHELL_TEMP_PREFIX}case"
    workspace.mkdir()
    policy = DockerExecutionPolicy(cpus="1.5")
    env = {"PATH": "/bin"}
    policy.spawn(workspace=workspace, env=env, command=("/bin/sh",))

    command = recorded["command"]
    assert "-v" not in command
    assert "-w" in command
    w_index = command.index("-w")
    assert command[w_index + 1] == "/"
    assert "--cpus" in command
    assert "--network" in command and "none" in command
    assert command[-2:] == [policy.image, "/bin/sh"]


def test_docker_policy_validates_cpus() -> None:
    with pytest.raises(ValueError):
        DockerExecutionPolicy(cpus="  ")


def test_docker_policy_validates_user() -> None:
    with pytest.raises(ValueError):
        DockerExecutionPolicy(user="  ")


def test_docker_policy_read_only_and_user(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(_execution.shutil, "which", lambda _: "/usr/bin/docker")

    recorded: dict[str, list[str]] = {}

    class DummyProcess:
        pass

    def fake_launch(command, *, env, cwd, preexec_fn, start_new_session):  # noqa: ANN001
        recorded["command"] = list(command)
        return DummyProcess()

    monkeypatch.setattr(_execution, "_launch_subprocess", fake_launch)

    workspace = tmp_path
    policy = DockerExecutionPolicy(read_only_rootfs=True, user="1000:1000")
    policy.spawn(workspace=workspace, env={"PATH": "/bin"}, command=("/bin/sh",))

    command = recorded["command"]
    assert "--read-only" in command
    assert "--user" in command
    user_index = command.index("--user")
    assert command[user_index + 1] == "1000:1000"


def test_docker_policy_resolve_missing_binary(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_execution.shutil, "which", lambda _: None)
    policy = DockerExecutionPolicy()
    with pytest.raises(RuntimeError):
        policy._resolve_binary()

```

---

## High-Level Overview

**Module Description:**
Create a fake ``resource`` module for testing.

**Summary:**
- **Imports**: 10 modules/functions imported
- **Classes**: 12 class definitions
- **Functions**: 34 function definitions

---

## Detailed Walkthrough

### Classes

#### `_BaseResource` (line 26)

**Methods**: `__init__`, `setrlimit`

#### `DummyProcess` (line 78)

#### `DummyProcess` (line 112)

#### `DummyProcess` (line 147)

#### `DummyProcess` (line 170)

#### `DummyProcess` (line 195)

#### `Custom` (line 260)

**Methods**: `__str__`

#### `DummyProcess` (line 286)

#### `DummyProcess` (line 339)

#### `DummyProcess` (line 380)

#### `_Resource` (line 42)

**Methods**: `prlimit`

#### `_Resource` (line 48)

### Functions

#### `_make_resource()` (line 19)

Create a fake ``resource`` module for testing.

#### `test_host_policy_validations()` (line 54)

#### `test_host_policy_requires_resource_for_limits(monkeypatch)` (line 65)

#### `test_host_policy_applies_prlimit(monkeypatch, tmp_path)` (line 71)

#### `test_host_policy_uses_preexec_on_macos(monkeypatch, tmp_path)` (line 105)

#### `test_host_policy_respects_process_group_flag(monkeypatch, tmp_path)` (line 138)

#### `test_host_policy_falls_back_to_rlimit_data(monkeypatch, tmp_path)` (line 163)

#### `test_codex_policy_spawns_codex_cli(monkeypatch, tmp_path)` (line 192)

#### `test_codex_policy_auto_platform_linux(monkeypatch)` (line 230)

#### `test_codex_policy_auto_platform_macos(monkeypatch)` (line 236)

#### `test_codex_policy_resolve_missing_binary(monkeypatch)` (line 242)

#### `test_codex_policy_auto_platform_failure(monkeypatch)` (line 249)

#### `test_codex_policy_formats_override_values()` (line 256)

#### `test_codex_policy_sorts_config_overrides(monkeypatch)` (line 267)

#### `test_docker_policy_spawns_docker_run(monkeypatch, tmp_path)` (line 283)

#### `test_docker_policy_rejects_cpu_limit()` (line 322)

#### `test_docker_policy_validates_memory()` (line 327)

#### `test_docker_policy_skips_mount_for_temp_workspace(monkeypatch, tmp_path)` (line 332)

#### `test_docker_policy_validates_cpus()` (line 365)

#### `test_docker_policy_validates_user()` (line 370)

#### `test_docker_policy_read_only_and_user(monkeypatch, tmp_path)` (line 375)

#### `test_docker_policy_resolve_missing_binary(monkeypatch)` (line 400)

#### `fake_launch(command)` (line 81)

#### `fake_launch(command)` (line 115)

#### `fake_launch(command)` (line 150)

#### `fake_launch(command)` (line 173)

#### `fake_launch(command)` (line 198)

#### `fake_launch(command)` (line 289)

#### `fake_launch(command)` (line 342)

#### `fake_launch(command)` (line 383)

#### `__init__(self)` (line 33)

#### `setrlimit(self, resource_name, limits)` (line 37)

#### `__str__(self)` (line 261)

#### `prlimit(self, pid, resource_name, limits)` (line 43)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain.agents.middleware._execution`
- `langchain.agents.middleware.shell_tool.CodexSandboxExecutionPolicy`
- `langchain.agents.middleware.shell_tool.DockerExecutionPolicy`
- `langchain.agents.middleware.shell_tool.HostExecutionPolicy`
- `os`
- `pathlib.Path`
- `pytest`
- `shutil`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_execution_policies.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
