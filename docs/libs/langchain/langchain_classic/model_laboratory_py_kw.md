# Keywords: libs/langchain/langchain_classic/model_laboratory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/model_laboratory.py`.

---

### Classs

#### `ModelLaboratory`

- **Type**: class
- **Description**: A utility to experiment with and compare the performance of different models.
- **Line**: 15
- **Reference**: [libs/langchain/langchain_classic/model_laboratory.py:15](../libs/langchain/langchain_classic/model_laboratory_docs.md)
- **Methods**: `__init__`, `from_llms`, `compare`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the ModelLaboratory with chains to experiment with.

Args:
    chains: A sequence of chains to experiment with.
        Each chain must have exactly one input and one output variable.
    n
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/model_laboratory.py:18](../libs/langchain/langchain_classic/model_laboratory_docs.md)
- **Arguments**: `self`, `chains`, `names`

#### `compare`

- **Type**: function
- **Description**: Compare model outputs on an input text.

If a prompt was provided with starting the laboratory, then this text will be
fed into the prompt. If no prompt was provided, then the input text is the
entire
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/model_laboratory.py:83](../libs/langchain/langchain_classic/model_laboratory_docs.md)
- **Arguments**: `self`, `text`

#### `from_llms`

- **Type**: function
- **Description**: Initialize the ModelLaboratory with LLMs and an optional prompt.

Args:
    llms: A list of LLMs to experiment with.
    prompt: An optional prompt to use with the LLMs.
        If provided, the promp
- **Line**: 62
- **Reference**: [libs/langchain/langchain_classic/model_laboratory.py:62](../libs/langchain/langchain_classic/model_laboratory_docs.md)
- **Arguments**: `cls`, `llms`, `prompt`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core.language_models.llms.BaseLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.BaseLLM

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `langchain_core.utils.input.get_color_mapping`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.get_color_mapping

#### `langchain_core.utils.input.print_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.print_text

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Compare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Experiment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Length`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `chain_colors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `chain_range`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `color`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `corresponding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `entire`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `enumerate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `exactly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `experiment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `get_color_mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py

#### `initialized`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/model_laboratory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
