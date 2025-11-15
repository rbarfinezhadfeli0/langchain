# Documentation: apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/freetv-app/apispec.json`
- **Type**: .json
- **Size**: 2908 bytes
- **Lines**: 100

## Original Source

```json
{
   "openapi": "3.0.1",
   "info": {
      "title": "News Plugin",
      "description": "A plugin that allows the user to obtain and summary latest news using ChatGPT. If you do not know the user's username, ask them first before making queries to the plugin. Otherwise, use the username \"global\".",
      "version": "v1"
   },
   "servers": [
      {
         "url": "https://staging2.freetv-app.com"
      }
   ],
   "paths": {
      "/services": {
         "get": {
            "summary": "Query the latest news",
            "description": "Get the current latest news to user",
            "operationId": "getLatestNews",
            "parameters": [
               {
                  "in": "query",
                  "name": "mobile",
                  "schema": {
                     "type": "integer",
                     "enum": [
                        1
                     ]
                  },
                  "required": true
               },
               {
                  "in": "query",
                  "name": "funcs",
                  "schema": {
                     "type": "string",
                     "enum": [
                        "getLatestNewsForChatGPT"
                     ]
                  },
                  "required": true
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "content": {
                     "application/json": {
                        "schema": {
                           "$ref": "#/components/schemas/ApiResponse"
                        }
                     }
                  }
               }
            }
         }
      }
   },
   "components": {
      "schemas": {
         "ApiResponse": {
            "title": "ApiResponse",
            "required": [
               "getLatestNewsForChatGPT"
            ],
            "type": "object",
            "properties": {
               "getLatestNewsForChatGPT": {
                  "title": "Result of Latest News",
                  "type": "array",
                  "items": {
                     "$ref": "#/components/schemas/NewsItem"
                  },
                  "description": "The list of latest news."
               }
            }
         },
         "NewsItem": {
            "type": "object",
            "properties": {
               "ref": {
                  "title": "News Url",
                  "type": "string"
               },
               "title": {
                  "title": "News Title",
                  "type": "string"
               },
               "thumbnail": {
                  "title": "News Thumbnail",
                  "type": "string"
               },
               "created": {
                  "title": "News Published Time",
                  "type": "string"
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

Look for tests in `tests/` directories matching `test_apispec.json` or `libs_langchain_tests_unit_tests_examples_test_specs_freetv-app_apispec.json_test.py`
