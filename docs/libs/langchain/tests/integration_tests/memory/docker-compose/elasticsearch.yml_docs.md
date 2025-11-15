# File Documentation: libs/langchain/tests/integration_tests/memory/docker-compose/elasticsearch.yml

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/memory/docker-compose/elasticsearch.yml`
- **Filename**: `elasticsearch.yml`
- **Extension**: `.yml`
- **Size**: 933 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/integration_tests/memory/docker-compose/elasticsearch.yml`.

## Original Source

```yml
version: "3"

services:
  elasticsearch:
    image: docker.elastic.co/elasticsearch/elasticsearch:8.9.0 # https://www.docker.elastic.co/r/elasticsearch/elasticsearch
    environment:
      - discovery.type=single-node
      - xpack.security.enabled=false # security has been disabled, so no login or password is required.
      - xpack.security.http.ssl.enabled=false
    ports:
      - "9200:9200"
    healthcheck:
      test:
        [
          "CMD-SHELL",
          "curl --silent --fail http://localhost:9200/_cluster/health || exit 1",
        ]
      interval: 10s
      retries: 60

  kibana:
    image: docker.elastic.co/kibana/kibana:8.9.0
    environment:
      - ELASTICSEARCH_URL=http://elasticsearch:9200
    ports:
      - "5601:5601"
    healthcheck:
      test:
        [
          "CMD-SHELL",
          "curl --silent --fail http://localhost:5601/login || exit 1",
        ]
      interval: 10s
      retries: 60

```

## High-Level Overview

**File**: `libs/langchain/tests/integration_tests/memory/docker-compose/elasticsearch.yml`

This file contains 35 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yml` format.

The file contains 35 lines of configuration data.

## Related Files

- **Source**: [libs/langchain/tests/integration_tests/memory/docker-compose/elasticsearch.yml](../../../../../../libs/langchain/tests/integration_tests/memory/docker-compose/elasticsearch.yml)
- **Keyword Index**: [elasticsearch.yml_kw.md](./elasticsearch.yml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

