# File Documentation: libs/langchain/tests/unit_tests/examples/test_specs/datasette/apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/datasette/apispec.json`
- **Filename**: `apispec.json`
- **Extension**: `.json`
- **Size**: 1,982 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/examples/test_specs/datasette/apispec.json`.

## Original Source

```json
{
   "openapi": "3.0.1",
   "info": {
      "title": "Datasette API",
      "description": "Execute SQL queries against a Datasette database and return the results as JSON",
      "version": "v1"
   },
   "servers": [
      {
         "url": "https://datasette.io"
      }
   ],
   "paths": {
      "/content.json": {
         "get": {
            "operationId": "query",
            "summary": "Execute a SQLite SQL query against the content database",
            "description": "Accepts SQLite SQL query, returns JSON. Does not allow PRAGMA statements.",
            "parameters": [
               {
                  "name": "sql",
                  "in": "query",
                  "description": "The SQL query to be executed",
                  "required": true,
                  "schema": {
                     "type": "string"
                  }
               },
               {
                  "name": "_shape",
                  "in": "query",
                  "description": "The shape of the response data. Must be \"array\"",
                  "required": true,
                  "schema": {
                     "type": "string",
                     "enum": [
                        "array"
                     ]
                  }
               }
            ],
            "responses": {
               "200": {
                  "description": "Successful SQL results",
                  "content": {
                     "application/json": {
                        "schema": {
                           "type": "array",
                           "items": {
                              "type": "object"
                           }
                        }
                     }
                  }
               },
               "400": {
                  "description": "Bad request"
               },
               "500": {
                  "description": "Internal server error"
               }
            }
         }
      }
   }
}
```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/examples/test_specs/datasette/apispec.json`

This file contains 66 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 66 lines of configuration data.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/examples/test_specs/datasette/apispec.json](../../../../../../../libs/langchain/tests/unit_tests/examples/test_specs/datasette/apispec.json)
- **Keyword Index**: [apispec.json_kw.md](./apispec.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

