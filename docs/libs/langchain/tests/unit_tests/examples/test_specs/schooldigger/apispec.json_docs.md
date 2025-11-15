# File Documentation: libs/langchain/tests/unit_tests/examples/test_specs/schooldigger/apispec.json

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/examples/test_specs/schooldigger/apispec.json`
- **Filename**: `apispec.json`
- **Extension**: `.json`
- **Size**: 87,905 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/examples/test_specs/schooldigger/apispec.json`.

## Original Source

```json
{
   "swagger": "2.0",
   "info": {
      "version": "v2.0",
      "title": "SchoolDigger API V2.0",
      "description": "Get detailed data on over 120,000 schools and 18,500 districts in the U.S.<br />Version 2.0 incorporates the ATTOM School Boundary Level add-on and spending per pupil metrics",
      "termsOfService": "https://developer.schooldigger.com/termsofservice",
      "contact": {
         "name": "SchoolDigger",
         "email": "api@schooldigger.com"
      }
   },
   "host": "api.schooldigger.com",
   "schemes": [
      "https"
   ],
   "paths": {
      "/v2.0/autocomplete/schools": {
         "get": {
            "tags": [
               "Autocomplete"
            ],
            "summary": "Returns a simple and quick list of schools for use in a client-typed autocomplete",
            "description": "",
            "operationId": "Autocomplete_GetSchools",
            "consumes": [],
            "produces": [
               "application/json"
            ],
            "parameters": [
               {
                  "name": "q",
                  "in": "query",
                  "description": "Search term for autocomplete (e.g. 'Lincol') (required)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "qSearchCityStateName",
                  "in": "query",
                  "description": "Extend the search term to include city and state (e.g. 'Lincoln el paso' matches Lincoln Middle School in El Paso) (optional)",
                  "required": false,
                  "type": "boolean"
               },
               {
                  "name": "st",
                  "in": "query",
                  "description": "Two character state (e.g. 'CA') (optional -- leave blank to search entire U.S.)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "level",
                  "in": "query",
                  "description": "Search for schools at this level only. Valid values: 'Elementary', 'Middle', 'High', 'Alt', 'Private' (optional - leave blank to search for all schools)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "boxLatitudeNW",
                  "in": "query",
                  "description": "Search within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional. Pro, Enterprise API levels only.)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "boxLongitudeNW",
                  "in": "query",
                  "description": "Search within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional. Pro, Enterprise API levels only.)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "boxLatitudeSE",
                  "in": "query",
                  "description": "Search within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional. Pro, Enterprise API levels only.)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "boxLongitudeSE",
                  "in": "query",
                  "description": "Search within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional. Pro, Enterprise API levels only.)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "returnCount",
                  "in": "query",
                  "description": "Number of schools to return. Valid values: 1-20. (default: 10)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "appID",
                  "in": "query",
                  "description": "Your API app id",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_ids"
               },
               {
                  "name": "appKey",
                  "in": "query",
                  "description": "Your API app key",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_keys"
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "schema": {
                     "$ref": "#/definitions/APIAutocompleteSchoolResult"
                  }
               }
            }
         }
      },
      "/v2.0/districts": {
         "get": {
            "tags": [
               "Districts"
            ],
            "summary": "Returns a list of districts",
            "description": "Search the SchoolDigger database for districts. You may use any combination of criteria as query parameters.",
            "operationId": "Districts_GetAllDistricts2",
            "consumes": [],
            "produces": [
               "application/json"
            ],
            "parameters": [
               {
                  "name": "st",
                  "in": "query",
                  "description": "Two character state (e.g. 'CA') - required",
                  "required": true,
                  "type": "string"
               },
               {
                  "name": "q",
                  "in": "query",
                  "description": "Search term - note: will match district name or city (optional)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "city",
                  "in": "query",
                  "description": "Search for districts in this city (optional)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "zip",
                  "in": "query",
                  "description": "Search for districts in this 5-digit zip code (optional)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "nearLatitude",
                  "in": "query",
                  "description": "Search for districts within (distanceMiles) of (nearLatitude)/(nearLongitude) (e.g. 44.982560) (optional) (Pro, Enterprise API levels only. Enterprise API level will flag districts that include lat/long in its attendance boundary.)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "nearLongitude",
                  "in": "query",
                  "description": "Search for districts within (distanceMiles) of (nearLatitude)/(nearLongitude) (e.g. -124.289185) (optional) (Pro, Enterprise API levels only. Enterprise API level will flag districts that include lat/long in its attendance boundary.)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "boundaryAddress",
                  "in": "query",
                  "description": "Full U.S. address: flag returned districts that include this address in its attendance boundary. Example: '123 Main St. AnyTown CA 90001' (optional) (Enterprise API level only)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "distanceMiles",
                  "in": "query",
                  "description": "Search for districts within (distanceMiles) of (nearLatitude)/(nearLongitude) (Default 50 miles) (optional) (Pro, Enterprise API levels only)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "isInBoundaryOnly",
                  "in": "query",
                  "description": "Return only the districts that include given location (nearLatitude/nearLongitude) or (boundaryAddress) in its attendance boundary (Enterprise API level only)",
                  "required": false,
                  "type": "boolean"
               },
               {
                  "name": "boxLatitudeNW",
                  "in": "query",
                  "description": "Search for districts within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "boxLongitudeNW",
                  "in": "query",
                  "description": "Search for districts within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "boxLatitudeSE",
                  "in": "query",
                  "description": "Search for districts within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "boxLongitudeSE",
                  "in": "query",
                  "description": "Search for districts within a 'box' defined by (BoxLatitudeNW/BoxLongitudeNW) to (BoxLongitudeSE/BoxLatitudeSE) (optional)",
                  "required": false,
                  "type": "number",
                  "format": "double"
               },
               {
                  "name": "page",
                  "in": "query",
                  "description": "Page number to retrieve (optional, default: 1)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "perPage",
                  "in": "query",
                  "description": "Number of districts to retrieve on a page (50 max) (optional, default: 10)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "sortBy",
                  "in": "query",
                  "description": "Sort list. Values are: districtname, distance, rank. For descending order, precede with '-' i.e. -districtname (optional, default: districtname)",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "includeUnrankedDistrictsInRankSort",
                  "in": "query",
                  "description": "If sortBy is 'rank', this boolean determines if districts with no rank are included in the result (optional, default: false)",
                  "required": false,
                  "type": "boolean"
               },
               {
                  "name": "appID",
                  "in": "query",
                  "description": "Your API app id",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_ids"
               },
               {
                  "name": "appKey",
                  "in": "query",
                  "description": "Your API app key",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_keys"
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "schema": {
                     "$ref": "#/definitions/APIDistrictList2"
                  }
               }
            }
         }
      },
      "/v2.0/districts/{id}": {
         "get": {
            "tags": [
               "Districts"
            ],
            "summary": "Returns a detailed record for one district",
            "description": "Retrieve a single district record from the SchoolDigger database",
            "operationId": "Districts_GetDistrict2",
            "consumes": [],
            "produces": [
               "application/json"
            ],
            "parameters": [
               {
                  "name": "id",
                  "in": "path",
                  "description": "The 7 digit District ID (e.g. 0642150)",
                  "required": true,
                  "type": "string"
               },
               {
                  "name": "appID",
                  "in": "query",
                  "description": "Your API app id",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_ids"
               },
               {
                  "name": "appKey",
                  "in": "query",
                  "description": "Your API app key",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_keys"
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "schema": {
                     "$ref": "#/definitions/APIDistrict12"
                  }
               }
            }
         }
      },
      "/v2.0/rankings/schools/{st}": {
         "get": {
            "tags": [
               "Rankings"
            ],
            "summary": "Returns a SchoolDigger school ranking list",
            "operationId": "Rankings_GetSchoolRank2",
            "consumes": [],
            "produces": [
               "application/json"
            ],
            "parameters": [
               {
                  "name": "st",
                  "in": "path",
                  "description": "Two character state (e.g. 'CA')",
                  "required": true,
                  "type": "string"
               },
               {
                  "name": "year",
                  "in": "query",
                  "description": "The ranking year (leave blank for most recent year)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "level",
                  "in": "query",
                  "description": "Level of ranking: 'Elementary', 'Middle', or 'High'",
                  "required": false,
                  "type": "string"
               },
               {
                  "name": "page",
                  "in": "query",
                  "description": "Page number to retrieve (optional, default: 1)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "perPage",
                  "in": "query",
                  "description": "Number of schools to retrieve on a page (50 max) (optional, default: 10)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "appID",
                  "in": "query",
                  "description": "Your API app id",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_ids"
               },
               {
                  "name": "appKey",
                  "in": "query",
                  "description": "Your API app key",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_keys"
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "schema": {
                     "$ref": "#/definitions/APISchoolListRank2"
                  }
               }
            }
         }
      },
      "/v2.0/rankings/districts/{st}": {
         "get": {
            "tags": [
               "Rankings"
            ],
            "summary": "Returns a SchoolDigger district ranking list",
            "operationId": "Rankings_GetRank_District",
            "consumes": [],
            "produces": [
               "application/json"
            ],
            "parameters": [
               {
                  "name": "st",
                  "in": "path",
                  "description": "Two character state (e.g. 'CA')",
                  "required": true,
                  "type": "string"
               },
               {
                  "name": "year",
                  "in": "query",
                  "description": "The ranking year (leave blank for most recent year)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "page",
                  "in": "query",
                  "description": "Page number to retrieve (optional, default: 1)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "perPage",
                  "in": "query",
                  "description": "Number of districts to retrieve on a page (50 max) (optional, default: 10)",
                  "required": false,
                  "type": "integer",
                  "format": "int32"
               },
               {
                  "name": "appID",
                  "in": "query",
                  "description": "Your API app id",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_ids"
               },
               {
                  "name": "appKey",
                  "in": "query",
                  "description": "Your API app key",
                  "required": true,
                  "type": "string",
                  "x-data-threescale-name": "app_keys"
               }
            ],
            "responses": {
               "200": {
                  "description": "OK",
                  "schema": {
                     "$ref": "#/definitions/APIDistrictListRank2"
                  }
               }
            }
         }
      },
      "/v2.0/schools": {
         "get": {
            "tags": [
               "Schools"
            ],
            "summary": "Returns a list of schools",
            "description": "Search the SchoolDigger database for schools. You may use any combination of criteria as query parameters.",
            "operationId": "Schools_GetAllSchools20",
            "consumes": [],
            "produces": [
               "application/json"
            ],
            "parameters": [
```

*(Showing first 500 of 2226 lines)*

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/examples/test_specs/schooldigger/apispec.json`

This file contains 2,226 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 2,226 lines of configuration data.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/examples/test_specs/schooldigger/apispec.json](../../../../../../../libs/langchain/tests/unit_tests/examples/test_specs/schooldigger/apispec.json)
- **Keyword Index**: [apispec.json_kw.md](./apispec.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

