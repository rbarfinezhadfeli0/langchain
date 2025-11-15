# Documentation: Dockerfile

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/chains/docker-compose-ontotext-graphdb/Dockerfile`
- **Type**: no extension
- **Size**: 418 bytes
- **Lines**: 9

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

## Overview

File type: 

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_Dockerfile` or `libs_langchain_tests_integration_tests_chains_docker-compose-ontotext-graphdb_Dockerfile_test.py`
