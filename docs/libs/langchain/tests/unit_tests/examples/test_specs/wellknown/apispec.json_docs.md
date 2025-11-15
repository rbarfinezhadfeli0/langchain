# File Documentation: libs/langchain/tests/unit_tests/examples/test_specs/wellknown/apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/wellknown/apispec.json`
- **Filename**: `apispec.json`
- **Extension**: `.json`
- **Size**: 1,324 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/examples/test_specs/wellknown/apispec.json`.

## Original Source

```json
{
   "openapi": "3.0.0",
   "info": {
      "version": "1.0.0",
      "title": "Wellknown",
      "description": "A registry of AI Plugins.",
      "contact": {
         "name": "Wellknown",
         "url": "https://wellknown.ai",
         "email": "cfortuner@gmail.com"
      },
      "x-logo": {
         "url": "http://localhost:3001/logo.png"
      }
   },
   "servers": [
      {
         "url": "https://wellknown.ai/api"
      }
   ],
   "paths": {
      "/plugins": {
         "get": {
            "operationId": "getProvider",
            "tags": [
               "Plugins"
            ],
            "summary": "List all the Wellknown AI Plugins.",
            "description": "List all the Wellknown AI Plugins. Returns ai-plugin.json objects in an array",
            "parameters": [],
            "responses": {
               "200": {
                  "description": "OK"
               }
            }
         }
      },
      "/api/plugins": {
         "get": {
            "description": "Returns a list of Wellknown ai-plugins json objects from the Wellknown ai-plugins registry.",
            "responses": {
               "200": {
                  "description": "A list of Wellknown ai-plugins json objects."
               }
            }
         }
      }
   },
   "components": {},
   "tags": []
}
```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/examples/test_specs/wellknown/apispec.json`

This file contains 51 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 51 lines of configuration data.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/examples/test_specs/wellknown/apispec.json](../../../../../../../libs/langchain/tests/unit_tests/examples/test_specs/wellknown/apispec.json)
- **Keyword Index**: [apispec.json_kw.md](./apispec.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

