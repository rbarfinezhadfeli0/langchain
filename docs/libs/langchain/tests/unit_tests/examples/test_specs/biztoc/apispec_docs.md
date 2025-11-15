# Documentation: apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/biztoc/apispec.json`
- **Type**: .json
- **Size**: 975 bytes
- **Lines**: 36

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

## Overview

This is a configuration file in JSON format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_apispec.json` or `libs_langchain_tests_unit_tests_examples_test_specs_biztoc_apispec.json_test.py`
