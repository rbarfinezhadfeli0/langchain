# File Documentation: libs/langchain_v1/tests/unit_tests/agents/memory_assert.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/memory_assert.py`
- **Filename**: `memory_assert.py`
- **Extension**: `.py`
- **Size**: 1,870 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/memory_assert.py`.

## Original Source

```py
import os
import tempfile
from collections import defaultdict
from functools import partial

from langgraph.checkpoint.base import (
    ChannelVersions,
    Checkpoint,
    CheckpointMetadata,
    SerializerProtocol,
)
from langgraph.checkpoint.memory import InMemorySaver, PersistentDict
from langgraph.pregel._checkpoint import copy_checkpoint


class MemorySaverAssertImmutable(InMemorySaver):
    storage_for_copies: defaultdict[str, dict[str, dict[str, Checkpoint]]]

    def __init__(
        self,
        *,
        serde: SerializerProtocol | None = None,
        put_sleep: float | None = None,
    ) -> None:
        _, filename = tempfile.mkstemp()
        super().__init__(serde=serde, factory=partial(PersistentDict, filename=filename))
        self.storage_for_copies = defaultdict(lambda: defaultdict(dict))
        self.put_sleep = put_sleep
        self.stack.callback(os.remove, filename)

    def put(
        self,
        config: dict,
        checkpoint: Checkpoint,
        metadata: CheckpointMetadata,
        new_versions: ChannelVersions,
    ) -> None:
        if self.put_sleep:
            import time

            time.sleep(self.put_sleep)
        # assert checkpoint hasn't been modified since last written
        thread_id = config["configurable"]["thread_id"]
        checkpoint_ns = config["configurable"]["checkpoint_ns"]
        if saved := super().get(config):
            assert (
                self.serde.loads_typed(
                    self.storage_for_copies[thread_id][checkpoint_ns][saved["id"]]
                )
                == saved
            )
        self.storage_for_copies[thread_id][checkpoint_ns][checkpoint["id"]] = (
            self.serde.dumps_typed(copy_checkpoint(checkpoint))
        )
        # call super to write checkpoint
        return super().put(config, checkpoint, metadata, new_versions)

```

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/memory_assert.py`

This file contains 57 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `tempfile`
- `collections import defaultdict`
- `functools import partial`
- `langgraph.checkpoint.base import (`
- `langgraph.checkpoint.memory import InMemorySaver, PersistentDict`
- `langgraph.pregel._checkpoint import copy_checkpoint`

#### Classes

This file defines the following classes:

- `MemorySaverAssertImmutable`

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/memory_assert.py](../../../../../libs/langchain_v1/tests/unit_tests/agents/memory_assert.py)
- **Keyword Index**: [memory_assert.py_kw.md](./memory_assert.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

