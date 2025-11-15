# File Documentation: libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/Dockerfile

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/Dockerfile`
- **Filename**: `Dockerfile`
- **Extension**: `none`
- **Size**: 418 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/Dockerfile`.

## Original Source

```text
FROM ontotext/graphdb:10.5.1
RUN mkdir -p /opt/graphdb/dist/data/repositories/starwars
COPY config-starwars.ttl /opt/graphdb/dist/data/repositories/starwars/config.ttl
RUN mkdir -p /opt/graphdb/dist/data/repositories/langchain
COPY config-langchain.ttl /opt/graphdb/dist/data/repositories/langchain/config.ttl
COPY starwars-data.trig /
COPY berners-lee-card.ttl /
COPY graphdb_create.sh /run.sh
ENTRYPOINT bash /run.sh
```

## High-Level Overview

**File**: `libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/Dockerfile`

This file contains 9 lines of code/content.

### File Analysis

This file contains 9 lines.

## Related Files

- **Source**: [libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/Dockerfile](../../../../../../libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/Dockerfile)
- **Keyword Index**: [Dockerfile_kw.md](./Dockerfile_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

