# Keywords: libs/standard-tests/langchain_tests/integration_tests/retrievers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/langchain_tests/integration_tests/retrievers.py`.

---

### Classs

#### `RetrieversIntegrationTests`

- **Type**: class
- **Description**: Base class for retrievers integration tests.
- **Line**: 12
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:12](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Methods**: `retriever_constructor`, `retriever_constructor_params`, `retriever_query_example`, `num_results_arg_name`, `retriever`, `test_k_constructor_param`, `test_invoke_with_k_kwarg`, `test_invoke_returns_documents`

### Functions

#### `num_results_arg_name`

- **Type**: function
- **Description**: Returns the name of the parameter for the number of results returned.

Usually something like `k` or `top_k`.
- **Line**: 32
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:32](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`

#### `retriever`

- **Type**: function
- **Description**: Return retriever fixture.
- **Line**: 41
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:41](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`

#### `retriever_constructor`

- **Type**: function
- **Description**: A `BaseRetriever` subclass to be tested.
- **Line**: 17
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:17](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`

#### `retriever_constructor_params`

- **Type**: function
- **Description**: Returns a dictionary of parameters to pass to the retriever constructor.
- **Line**: 22
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:22](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`

#### `retriever_query_example`

- **Type**: function
- **Description**: Returns a str representing the `query` of an example retriever call.
- **Line**: 28
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:28](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`

#### `test_invoke_returns_documents`

- **Type**: function
- **Description**: Test invoke returns documents.

If invoked with the example params, the retriever should return a list of
Documents.

??? note "Troubleshooting"

    If this test fails, the retriever's invoke method 
- **Line**: 152
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:152](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`, `retriever`

#### `test_invoke_with_k_kwarg`

- **Type**: function
- **Description**: Test the number of results parameter in `invoke`.

Test that the invoke method accepts a parameter representing
the number of documents to return.

By default, the parameter is named, but it can be ov
- **Line**: 101
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:101](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`, `retriever`

#### `test_k_constructor_param`

- **Type**: function
- **Description**: Test the number of results constructor parameter.

Test that the retriever constructor accepts a parameter representing
the number of documents to return.

By default, the parameter tested is named `k
- **Line**: 45
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/retrievers.py:45](../libs/standard-tests/langchain_tests/integration_tests/retrievers_docs.md)
- **Arguments**: `self`

### Imports

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `langchain_tests.base.BaseStandardTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.base.BaseStandardTests

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `BaseStandardTests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Integration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `MyRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Troubleshooting`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `Usually`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `_get_relevant_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `accepts`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `configuring`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `confirm`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `correct`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `doesn`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `fails`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `fixture`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `information`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `integration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `invoked`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `items`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py

#### `langchain_tests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/retrievers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
