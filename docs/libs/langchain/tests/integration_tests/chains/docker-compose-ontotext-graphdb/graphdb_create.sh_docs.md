# File Documentation: libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/graphdb_create.sh

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/graphdb_create.sh`
- **Filename**: `graphdb_create.sh`
- **Extension**: `.sh`
- **Size**: 962 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/graphdb_create.sh`.

## Original Source

```sh
#! /bin/bash
GRAPHDB_URI="http://localhost:7200/"

echo -e "\nUsing GraphDB: ${GRAPHDB_URI}"

function startGraphDB {
 echo -e "\nStarting GraphDB..."
 exec /opt/graphdb/dist/bin/graphdb
}

function waitGraphDBStart {
  echo -e "\nWaiting GraphDB to start..."
  for _ in $(seq 1 5); do
    CHECK_RES=$(curl --silent --write-out '%{http_code}' --output /dev/null ${GRAPHDB_URI}/rest/repositories)
    if [ "${CHECK_RES}" = '200' ]; then
        echo -e "\nUp and running"
        break
    fi
    sleep 30s
    echo "CHECK_RES: ${CHECK_RES}"
  done
}

function loadData {
  echo -e "\nImporting starwars-data.trig"
  curl -X POST -H "Content-Type: application/x-trig" -T /starwars-data.trig ${GRAPHDB_URI}/repositories/starwars/statements

  echo -e "\nImporting berners-lee-card.ttl"
  curl -X POST -H "Content-Type:application/x-turtle" -T /berners-lee-card.ttl  ${GRAPHDB_URI}/repositories/langchain/statements
}

startGraphDB &
waitGraphDBStart
loadData
wait

```

## High-Level Overview

**File**: `libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/graphdb_create.sh`

This file contains 36 lines of code/content.

### File Analysis

This file contains 36 lines.

## Related Files

- **Source**: [libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/graphdb_create.sh](../../../../../../libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/graphdb_create.sh)
- **Keyword Index**: [graphdb_create.sh_kw.md](./graphdb_create.sh_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

