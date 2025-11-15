# Documentation: apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/calculator/apispec.json`
- **Type**: .json
- **Size**: 3265 bytes
- **Lines**: 111

## Original Source

```json
{
   "openapi": "3.0.1",
   "info": {
      "title": "Calculator Plugin",
      "description": "A plugin that allows the user to perform basic arithmetic operations like addition, subtraction, multiplication, division, power, and square root using ChatGPT.",
      "version": "v1"
   },
   "servers": [
      {
         "url": "https://chat-calculator-plugin.supportmirage.repl.co"
      }
   ],
   "paths": {
      "/calculator/{operation}/{a}/{b}": {
         "get": {
            "operationId": "calculate",
            "summary": "Perform a calculation",
            "parameters": [
               {
                  "in": "path",
                  "name": "operation",
                  "schema": {
                     "type": "string",
                     "enum": [
                        "add",
                        "subtract",
                        "multiply",
                        "divide",
                        "power"
                     ]
                  },
                  "required": true,
                  "description": "The operation to perform."
               },
               {
                  "in": "path",
                  "name": "a",
                  "schema": {
                     "type": "number"
                  },
                  "required": true,
                  "description": "The first operand."
               },
               {
                  "in": "path",
                  "name": "b",
                  "schema": {
                     "type": "number"
                  },
                  "required": true,
                  "description": "The second operand."
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "content": {
                     "application/json": {
                        "schema": {
                           "$ref": "#/components/schemas/calculateResponse"
                        }
                     }
                  }
               }
            }
         }
      },
      "/calculator/sqrt/{a}": {
         "get": {
            "operationId": "sqrt",
            "summary": "Find the square root of a number",
            "parameters": [
               {
                  "in": "path",
                  "name": "a",
                  "schema": {
                     "type": "number"
                  },
                  "required": true,
                  "description": "The number to find the square root of."
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "content": {
                     "application/json": {
                        "schema": {
                           "$ref": "#/components/schemas/calculateResponse"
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
         "calculateResponse": {
            "type": "object",
            "properties": {
               "result": {
                  "type": "number",
                  "description": "The result of the calculation."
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

Look for tests in `tests/` directories matching `test_apispec.json` or `libs_langchain_tests_unit_tests_examples_test_specs_calculator_apispec.json_test.py`
