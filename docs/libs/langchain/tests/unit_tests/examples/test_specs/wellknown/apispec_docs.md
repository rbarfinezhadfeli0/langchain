# Documentation: apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/wellknown/apispec.json`
- **Type**: .json
- **Size**: 1324 bytes
- **Lines**: 51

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

## Overview

This is a configuration file in JSON format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_apispec.json` or `libs_langchain_tests_unit_tests_examples_test_specs_wellknown_apispec.json_test.py`
