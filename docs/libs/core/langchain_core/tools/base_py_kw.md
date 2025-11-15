# Keywords: libs/core/langchain_core/tools/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tools/base.py`.

---

### Classs

#### `BaseTool`

- **Type**: class
- **Description**: Base class for all LangChain tools.

This abstract class defines the interface that all LangChain tools must implement.

Tools are components that can be called by agents to perform specific actions.
- **Line**: 390
- **Reference**: [libs/core/langchain_core/tools/base.py:390](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: `__init_subclass__`, `__init__`, `is_single_input`, `args`, `tool_call_schema`, `get_input_schema`, `invoke`, `_parse_input`, `_run`, `_filter_injected_args`

#### `BaseToolkit`

- **Type**: class
- **Description**: Base class for toolkits containing related tools.

A toolkit is a collection of related tools that can be used together
to accomplish a specific task or work with a particular system.
- **Line**: 1477
- **Reference**: [libs/core/langchain_core/tools/base.py:1477](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: `get_tools`

#### `InjectedToolArg`

- **Type**: class
- **Description**: Annotation for tool arguments that are injected at runtime.

Tool arguments annotated with this class are not included in the tool
schema sent to language models and are instead injected during execut
- **Line**: 1272
- **Reference**: [libs/core/langchain_core/tools/base.py:1272](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: 

#### `InjectedToolCallId`

- **Type**: class
- **Description**: Annotation for injecting the tool call ID.

This annotation is used to mark a tool parameter that should receive
the tool call ID at runtime.

```python
from typing import Annotated
from langchain_cor
- **Line**: 1302
- **Reference**: [libs/core/langchain_core/tools/base.py:1302](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: 

#### `SchemaAnnotationError`

- **Type**: class
- **Description**: Raised when args_schema is missing or has an incorrect type annotation.
- **Line**: 84
- **Reference**: [libs/core/langchain_core/tools/base.py:84](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: 

#### `ToolException`

- **Type**: class
- **Description**: Exception thrown when a tool execution error occurs.

This exception allows tools to signal errors without stopping the agent.
The error is handled according to the tool's handle_tool_error setting,
a
- **Line**: 378
- **Reference**: [libs/core/langchain_core/tools/base.py:378](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: 

#### `_DirectlyInjectedToolArg`

- **Type**: class
- **Description**: Annotation for tool arguments that are injected at runtime.

Injected via direct type annotation, rather than annotated metadata.

For example, `ToolRuntime` is a directly injected argument.

Note the
- **Line**: 1280
- **Reference**: [libs/core/langchain_core/tools/base.py:1280](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: 

#### `_SchemaConfig`

- **Type**: class
- **Description**: Configuration for Pydantic models generated from function signatures.
- **Line**: 270
- **Reference**: [libs/core/langchain_core/tools/base.py:270](../libs/core/langchain_core/tools/base_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the tool.

Raises:
    TypeError: If `args_schema` is not a subclass of pydantic `BaseModel` or
        `dict`.
- **Line**: 497
- **Reference**: [libs/core/langchain_core/tools/base.py:497](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `self`

#### `__init_subclass__`

- **Type**: function
- **Description**: Validate the tool class definition during subclass creation.

Args:
    **kwargs: Additional keyword arguments passed to the parent class.

Raises:
    SchemaAnnotationError: If `args_schema` has inco
- **Line**: 398
- **Reference**: [libs/core/langchain_core/tools/base.py:398](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `cls`

#### `_filter_injected_args`

- **Type**: function
- **Description**: Filter out injected tool arguments from the input dictionary.

Injected arguments are those annotated with `InjectedToolArg` or its
subclasses, or arguments in `FILTERED_ARGS` like `run_manager` and c
- **Line**: 717
- **Reference**: [libs/core/langchain_core/tools/base.py:717](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `self`, `tool_input`

#### `_format_output`

- **Type**: function
- **Description**: Format tool output as a `ToolMessage` if appropriate.

Args:
    content: The main content of the tool output.
    artifact: Any artifact data from the tool.
    tool_call_id: The ID of the tool call.
- **Line**: 1156
- **Reference**: [libs/core/langchain_core/tools/base.py:1156](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `content`, `artifact`, `tool_call_id`, `name`, `status`

#### `_function_annotations_are_pydantic_v1`

- **Type**: function
- **Description**: Check if all Pydantic annotations in a function are from V1.

Args:
    signature: The function signature to check.
    func: The function being checked.

Returns:
    True if all Pydantic annotations
- **Line**: 238
- **Reference**: [libs/core/langchain_core/tools/base.py:238](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `signature`, `func`

#### `_get_annotation_description`

- **Type**: function
- **Description**: Extract description from an Annotated type.

Args:
    arg_type: The type to extract description from.

Returns:
    The description string if found, None otherwise.
- **Line**: 100
- **Reference**: [libs/core/langchain_core/tools/base.py:100](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `arg_type`

#### `_get_filtered_args`

- **Type**: function
- **Description**: Get filtered arguments from a function's signature.

Args:
    inferred_model: The Pydantic model inferred from the function.
    func: The function to extract arguments from.
    filter_args: Argumen
- **Line**: 117
- **Reference**: [libs/core/langchain_core/tools/base.py:117](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `inferred_model`, `func`

#### `_get_runnable_config_param`

- **Type**: function
- **Description**: Find the parameter name for `RunnableConfig` in a function.

Args:
    func: The function to check.

Returns:
    The parameter name for `RunnableConfig`, or `None` if not found.
- **Line**: 1254
- **Reference**: [libs/core/langchain_core/tools/base.py:1254](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `func`

#### `_get_type_hints`

- **Type**: function
- **Description**: Get type hints from a function, handling partial functions.

Args:
    func: The function to get type hints from.

Returns:
    `dict` of type hints, or `None` if extraction fails.
- **Line**: 1237
- **Reference**: [libs/core/langchain_core/tools/base.py:1237](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `func`

#### `_handle_tool_error`

- **Type**: function
- **Description**: Handle tool execution errors based on the configured flag.

Args:
    e: The tool exception that occurred.
    flag: How to handle the error (`bool`, `str`, or `Callable`).

Returns:
    The error mes
- **Line**: 1087
- **Reference**: [libs/core/langchain_core/tools/base.py:1087](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `e`

#### `_handle_validation_error`

- **Type**: function
- **Description**: Handle validation errors based on the configured flag.

Args:
    e: The validation error that occurred.
    flag: How to handle the error (`bool`, `str`, or `Callable`).

Returns:
    The error messa
- **Line**: 1055
- **Reference**: [libs/core/langchain_core/tools/base.py:1055](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `e`

#### `_infer_arg_descriptions`

- **Type**: function
- **Description**: Infer argument descriptions from function docstring and annotations.

Args:
    fn: The function to infer descriptions from.
    parse_docstring: Whether to parse the docstring for descriptions.
    e
- **Line**: 187
- **Reference**: [libs/core/langchain_core/tools/base.py:187](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `fn`

#### `_is_annotated_type`

- **Type**: function
- **Description**: Check if a type is an Annotated type.

Args:
    typ: The type to check.

Returns:
    `True` if the type is an Annotated type, `False` otherwise.
- **Line**: 88
- **Reference**: [libs/core/langchain_core/tools/base.py:88](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `typ`

#### `_is_directly_injected_arg_type`

- **Type**: function
- **Description**: Check if a type annotation indicates a directly injected argument.

This is currently only used for `ToolRuntime`.
Checks if either the annotation itself is a subclass of `_DirectlyInjectedToolArg`
or
- **Line**: 1329
- **Reference**: [libs/core/langchain_core/tools/base.py:1329](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `type_`

#### `_is_injected_arg_type`

- **Type**: function
- **Description**: Check if a type annotation indicates an injected argument.

Args:
    type_: The type annotation to check.
    injected_type: The specific injected type to check for.

Returns:
    `True` if the type 
- **Line**: 1347
- **Reference**: [libs/core/langchain_core/tools/base.py:1347](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `type_`, `injected_type`

#### `_is_message_content_block`

- **Type**: function
- **Description**: Check if object is a valid message content block.

Validates content blocks for OpenAI or Anthropic format.

Args:
    obj: The object to check.

Returns:
    `True` if the object is a valid content b
- **Line**: 1204
- **Reference**: [libs/core/langchain_core/tools/base.py:1204](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `obj`

#### `_is_message_content_type`

- **Type**: function
- **Description**: Check if object is valid message content format.

Validates content for OpenAI or Anthropic format tool messages.

Args:
    obj: The object to check.

Returns:
    `True` if the object is valid messa
- **Line**: 1188
- **Reference**: [libs/core/langchain_core/tools/base.py:1188](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `obj`

#### `_is_pydantic_annotation`

- **Type**: function
- **Description**: Check if a type annotation is a Pydantic model.

Args:
    annotation: The type annotation to check.
    pydantic_version: The Pydantic version to check against ("v1" or "v2").

Returns:
    `True` if
- **Line**: 221
- **Reference**: [libs/core/langchain_core/tools/base.py:221](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `annotation`, `pydantic_version`

#### `_is_tool_call`

- **Type**: function
- **Description**: Check if the input is a tool call dictionary.

Args:
    x: The input to check.

Returns:
    `True` if the input is a tool call, `False` otherwise.
- **Line**: 1043
- **Reference**: [libs/core/langchain_core/tools/base.py:1043](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `x`

#### `_parse_input`

- **Type**: function
- **Description**: Parse and validate tool input using the args schema.

Args:
    tool_input: The raw input to the tool.
    tool_call_id: The ID of the tool call, if available.

Returns:
    The parsed and validated i
- **Line**: 612
- **Reference**: [libs/core/langchain_core/tools/base.py:612](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `self`, `tool_input`, `tool_call_id`

#### `_parse_python_function_docstring`

- **Type**: function
- **Description**: Parse function and argument descriptions from a docstring.

Assumes the function docstring follows Google Python style guide.

Args:
    function: The function to parse the docstring from.
    annotat
- **Line**: 146
- **Reference**: [libs/core/langchain_core/tools/base.py:146](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `function`, `annotations`

#### `_prep_run_args`

- **Type**: function
- **Description**: Prepare arguments for tool execution.

Args:
    value: The input value (`str`, `dict`, or `ToolCall`).
    config: The runnable configuration.
    **kwargs: Additional keyword arguments.

Returns:
  
- **Line**: 1119
- **Reference**: [libs/core/langchain_core/tools/base.py:1119](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `value`, `config`

#### `_replace_type_vars`

- **Type**: function
- **Description**: Replace `TypeVar`s in a type annotation with concrete types.

Args:
    type_: The type annotation to process.
    generic_map: Mapping of `TypeVar`s to concrete types.
    default_to_bound: Whether t
- **Line**: 1445
- **Reference**: [libs/core/langchain_core/tools/base.py:1445](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `type_`, `generic_map`

#### `_run`

- **Type**: function
- **Description**: Use the tool.

Add `run_manager: CallbackManagerForToolRun | None = None` to child
implementations to enable tracing.

Returns:
    The result of the tool execution.
- **Line**: 692
- **Reference**: [libs/core/langchain_core/tools/base.py:692](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `self`

#### `_stringify`

- **Type**: function
- **Description**: Convert content to string, preferring JSON format.

Args:
    content: The content to stringify.

Returns:
    String representation of the content.
- **Line**: 1222
- **Reference**: [libs/core/langchain_core/tools/base.py:1222](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `content`

#### `_to_args_and_kwargs`

- **Type**: function
- **Description**: Convert tool input to positional and keyword arguments.

Args:
    tool_input: The input to the tool.
    tool_call_id: The ID of the tool call, if available.

Returns:
    A tuple of `(positional_arg
- **Line**: 746
- **Reference**: [libs/core/langchain_core/tools/base.py:746](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `self`, `tool_input`, `tool_call_id`

#### `_validate_docstring_args_against_annotations`

- **Type**: function
- **Description**: Validate that docstring arguments match function annotations.

Args:
    arg_descriptions: Arguments described in the docstring.
    annotations: Type annotations from the function signature.

Raises:
- **Line**: 169
- **Reference**: [libs/core/langchain_core/tools/base.py:169](../libs/core/langchain_core/tools/base_docs.md)
- **Arguments**: `arg_descriptions`, `annotations`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `ArgsSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `AsyncCallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `BaseModelV1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `CallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Checks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `ChildTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `ContextT`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Exclude`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `FooBar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Google`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Infer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Injected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `InjectedRuntime`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Internal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
