# Keywords: libs/core/langchain_core/prompts/chat.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/chat.py`.

---

### Classs

#### `AIMessagePromptTemplate`

- **Type**: class
- **Description**: AI message prompt template. This is a message sent from the AI.
- **Line**: 658
- **Reference**: [libs/core/langchain_core/prompts/chat.py:658](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: 

#### `BaseChatPromptTemplate`

- **Type**: class
- **Description**: Base class for chat prompt templates.
- **Line**: 673
- **Reference**: [libs/core/langchain_core/prompts/chat.py:673](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: `lc_attributes`, `format`, `format_prompt`, `format_messages`, `pretty_repr`, `pretty_print`

#### `BaseStringMessagePromptTemplate`

- **Type**: class
- **Description**: Base class for message prompt templates that use a string prompt template.
- **Line**: 217
- **Reference**: [libs/core/langchain_core/prompts/chat.py:217](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: `from_template`, `from_template_file`, `format`, `format_messages`, `input_variables`, `pretty_repr`

#### `ChatMessagePromptTemplate`

- **Type**: class
- **Description**: Chat message prompt template.
- **Line**: 343
- **Reference**: [libs/core/langchain_core/prompts/chat.py:343](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: `format`

#### `ChatPromptTemplate`

- **Type**: class
- **Description**: Prompt template for chat models.

Use to create flexible templated prompts for chat models.

```python
from langchain_core.prompts import ChatPromptTemplate

template = ChatPromptTemplate(
    [
     
- **Line**: 774
- **Reference**: [libs/core/langchain_core/prompts/chat.py:774](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: `__init__`, `get_lc_namespace`, `__add__`, `validate_input_variables`, `from_template`, `from_messages`, `format_messages`, `partial`, `append`, `extend`

#### `HumanMessagePromptTemplate`

- **Type**: class
- **Description**: Human message prompt template. This is a message sent from the user.
- **Line**: 652
- **Reference**: [libs/core/langchain_core/prompts/chat.py:652](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: 

#### `MessagesPlaceholder`

- **Type**: class
- **Description**: Prompt template that assumes variable is already list of messages.

A placeholder which can be used to pass in a list of messages.

Direct usage:

    ```python
    from langchain_core.prompts import 
- **Line**: 55
- **Reference**: [libs/core/langchain_core/prompts/chat.py:55](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: `__init__`, `format_messages`, `input_variables`, `pretty_repr`

#### `SystemMessagePromptTemplate`

- **Type**: class
- **Description**: System message prompt template.

This is a message that is not sent to the user.
- **Line**: 664
- **Reference**: [libs/core/langchain_core/prompts/chat.py:664](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: 

#### `_ImageTemplateParam`

- **Type**: class
- **Description**: Class definition: _ImageTemplateParam
- **Line**: 382
- **Reference**: [libs/core/langchain_core/prompts/chat.py:382](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: 

#### `_StringImageMessagePromptTemplate`

- **Type**: class
- **Description**: Human message prompt template. This is a message sent from the user.
- **Line**: 386
- **Reference**: [libs/core/langchain_core/prompts/chat.py:386](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: `from_template`, `from_template_file`, `format_messages`, `input_variables`, `format`, `pretty_repr`

#### `_TextTemplateParam`

- **Type**: class
- **Description**: Class definition: _TextTemplateParam
- **Line**: 378
- **Reference**: [libs/core/langchain_core/prompts/chat.py:378](../libs/core/langchain_core/prompts/chat_docs.md)
- **Methods**: 

### Functions

#### `__add__`

- **Type**: function
- **Description**: Combine two prompt templates.

Args:
    other: Another prompt template.

Returns:
    Combined prompt template.
- **Line**: 983
- **Reference**: [libs/core/langchain_core/prompts/chat.py:983](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `self`, `other`

#### `__getitem__`

- **Type**: function
- **Description**: Use to index into the chat template.

Returns:
    If index is an int, returns the message at that index.
    If index is a slice, returns a new `ChatPromptTemplate`
    containing the messages in tha
- **Line**: 1261
- **Reference**: [libs/core/langchain_core/prompts/chat.py:1261](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `self`, `index`

#### `__init__`

- **Type**: function
- **Description**: Create a chat prompt template from a variety of message formats.

Args:
    messages: Sequence of message representations.

        A message can be represented using the following formats:

        1
- **Line**: 884
- **Reference**: [libs/core/langchain_core/prompts/chat.py:884](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `self`, `messages`

#### `__len__`

- **Type**: function
- **Description**: Return the length of the chat template.
- **Line**: 1275
- **Reference**: [libs/core/langchain_core/prompts/chat.py:1275](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `self`

#### `_convert_to_message_template`

- **Type**: function
- **Description**: Instantiate a message from a variety of message formats.

The message format can be one of the following:

- BaseMessagePromptTemplate
- BaseMessage
- 2-tuple of (role string, template); e.g., ("human
- **Line**: 1383
- **Reference**: [libs/core/langchain_core/prompts/chat.py:1383](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `message`, `template_format`

#### `_create_template_from_message_type`

- **Type**: function
- **Description**: Create a message prompt template from a message type and template string.

Args:
    message_type: str the type of the message template (e.g., "human", "ai", etc.)
    template: str the template strin
- **Line**: 1306
- **Reference**: [libs/core/langchain_core/prompts/chat.py:1306](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `message_type`, `template`, `template_format`

#### `_prompt_type`

- **Type**: function
- **Description**: Name of prompt type. Used for serialization.
- **Line**: 1280
- **Reference**: [libs/core/langchain_core/prompts/chat.py:1280](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `self`

#### `append`

- **Type**: function
- **Description**: Append a message to the end of the chat template.

Args:
    message: representation of a message to append.
- **Line**: 1237
- **Reference**: [libs/core/langchain_core/prompts/chat.py:1237](../libs/core/langchain_core/prompts/chat_docs.md)
- **Arguments**: `self`, `message`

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

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `BaseMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `BaseMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Building`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Carl`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `ChatMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `ChatPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Combined`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `DictPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Direct`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Equivalent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Equivalently`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Extend`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Formatted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `ImagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `ImageURL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/chat.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
