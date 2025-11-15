# Documentation: libs/langchain/langchain_classic/chains/router/base.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/chains/router/base.py`
- **Type**: .py
- **Size**: 4777 bytes (4.67 KB)
- **Lines**: 148
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Base classes for chain routing."""

from __future__ import annotations

from abc import ABC
from collections.abc import Mapping
from typing import Any, NamedTuple

from langchain_core.callbacks import (
    AsyncCallbackManagerForChainRun,
    CallbackManagerForChainRun,
    Callbacks,
)
from pydantic import ConfigDict
from typing_extensions import override

from langchain_classic.chains.base import Chain


class Route(NamedTuple):
    """A route to a destination chain."""

    destination: str | None
    next_inputs: dict[str, Any]


class RouterChain(Chain, ABC):
    """Chain that outputs the name of a destination chain and the inputs to it."""

    @property
    @override
    def output_keys(self) -> list[str]:
        return ["destination", "next_inputs"]

    def route(self, inputs: dict[str, Any], callbacks: Callbacks = None) -> Route:
        """Route inputs to a destination chain.

        Args:
            inputs: inputs to the chain
            callbacks: callbacks to use for the chain

        Returns:
            a Route object
        """
        result = self(inputs, callbacks=callbacks)
        return Route(result["destination"], result["next_inputs"])

    async def aroute(
        self,
        inputs: dict[str, Any],
        callbacks: Callbacks = None,
    ) -> Route:
        """Route inputs to a destination chain.

        Args:
            inputs: inputs to the chain
            callbacks: callbacks to use for the chain

        Returns:
            a Route object
        """
        result = await self.acall(inputs, callbacks=callbacks)
        return Route(result["destination"], result["next_inputs"])


class MultiRouteChain(Chain):
    """Use a single chain to route an input to one of multiple candidate chains."""

    router_chain: RouterChain
    """Chain that routes inputs to destination chains."""
    destination_chains: Mapping[str, Chain]
    """Chains that return final answer to inputs."""
    default_chain: Chain
    """Default chain to use when none of the destination chains are suitable."""
    silent_errors: bool = False
    """If `True`, use default_chain when an invalid destination name is provided."""

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        extra="forbid",
    )

    @property
    def input_keys(self) -> list[str]:
        """Will be whatever keys the router chain prompt expects."""
        return self.router_chain.input_keys

    @property
    def output_keys(self) -> list[str]:
        """Will always return text key."""
        return []

    def _call(
        self,
        inputs: dict[str, Any],
        run_manager: CallbackManagerForChainRun | None = None,
    ) -> dict[str, Any]:
        _run_manager = run_manager or CallbackManagerForChainRun.get_noop_manager()
        callbacks = _run_manager.get_child()
        route = self.router_chain.route(inputs, callbacks=callbacks)

        _run_manager.on_text(
            str(route.destination) + ": " + str(route.next_inputs),
            verbose=self.verbose,
        )
        if not route.destination:
            return self.default_chain(route.next_inputs, callbacks=callbacks)
        if route.destination in self.destination_chains:
            return self.destination_chains[route.destination](
                route.next_inputs,
                callbacks=callbacks,
            )
        if self.silent_errors:
            return self.default_chain(route.next_inputs, callbacks=callbacks)
        msg = f"Received invalid destination chain name '{route.destination}'"
        raise ValueError(msg)

    async def _acall(
        self,
        inputs: dict[str, Any],
        run_manager: AsyncCallbackManagerForChainRun | None = None,
    ) -> dict[str, Any]:
        _run_manager = run_manager or AsyncCallbackManagerForChainRun.get_noop_manager()
        callbacks = _run_manager.get_child()
        route = await self.router_chain.aroute(inputs, callbacks=callbacks)

        await _run_manager.on_text(
            str(route.destination) + ": " + str(route.next_inputs),
            verbose=self.verbose,
        )
        if not route.destination:
            return await self.default_chain.acall(
                route.next_inputs,
                callbacks=callbacks,
            )
        if route.destination in self.destination_chains:
            return await self.destination_chains[route.destination].acall(
                route.next_inputs,
                callbacks=callbacks,
            )
        if self.silent_errors:
            return await self.default_chain.acall(
                route.next_inputs,
                callbacks=callbacks,
            )
        msg = f"Received invalid destination chain name '{route.destination}'"
        raise ValueError(msg)

```

---

## High-Level Overview

**Module Description:**
Base classes for chain routing.

**Summary:**
- **Imports**: 11 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Classes

#### `Route` (line 20)

A route to a destination chain.

#### `RouterChain` (line 27)

Chain that outputs the name of a destination chain and the inputs to it.

**Methods**: `output_keys`, `route`

#### `MultiRouteChain` (line 66)

Use a single chain to route an input to one of multiple candidate chains.

**Methods**: `input_keys`, `output_keys`, `_call`

### Functions

#### `output_keys(self)` (line 32)

#### `route(self, inputs, callbacks)` (line 35)

Route inputs to a destination chain.

Args:
    inputs: inputs to the chain
    callbacks: callbacks to use for the chain

Returns:
    a Route object

#### `input_keys(self)` (line 84)

Will be whatever keys the router chain prompt expects.

#### `output_keys(self)` (line 89)

Will always return text key.

#### `_call(self, inputs, run_manager)` (line 93)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `abc.ABC`
- `collections.abc.Mapping`
- `langchain_classic.chains.base.Chain`
- `langchain_core.callbacks.AsyncCallbackManagerForChainRun`
- `langchain_core.callbacks.CallbackManagerForChainRun`
- `langchain_core.callbacks.Callbacks`
- `pydantic.ConfigDict`
- `typing.Any`
- `typing.NamedTuple`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/chains/router/base_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
