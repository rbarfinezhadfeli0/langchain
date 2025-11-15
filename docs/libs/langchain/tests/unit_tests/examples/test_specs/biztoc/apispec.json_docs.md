# File Documentation: libs/langchain/tests/unit_tests/examples/test_specs/biztoc/apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/biztoc/apispec.json`
- **Filename**: `apispec.json`
- **Extension**: `.json`
- **Size**: 975 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/examples/test_specs/biztoc/apispec.json`.

## Original Source

```json
{
   "openapi": "3.0.1",
   "info": {
      "title": "BizToc",
      "description": "Get the latest business news articles.",
      "version": "v1"
   },
   "servers": [
      {
         "url": "https://ai.biztoc.com"
      }
   ],
   "paths": {
      "/ai/news": {
         "get": {
            "operationId": "getNews",
            "summary": "Retrieves the latest news whose content contains the query string.",
            "parameters": [
               {
                  "in": "query",
                  "name": "query",
                  "schema": {
                     "type": "string"
                  },
                  "description": "Used to query news articles on their title and body. For example, ?query=apple will return news stories that have 'apple' in their title or body."
               }
            ],
            "responses": {
               "200": {
                  "description": "OK"
               }
            }
         }
      }
   }
}
```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/examples/test_specs/biztoc/apispec.json`

This file contains 36 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 36 lines of configuration data.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/examples/test_specs/biztoc/apispec.json](../../../../../../../libs/langchain/tests/unit_tests/examples/test_specs/biztoc/apispec.json)
- **Keyword Index**: [apispec.json_kw.md](./apispec.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

