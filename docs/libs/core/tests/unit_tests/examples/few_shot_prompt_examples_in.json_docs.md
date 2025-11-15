# File Documentation: libs/core/tests/unit_tests/examples/few_shot_prompt_examples_in.json

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/few_shot_prompt_examples_in.json`
- **Filename**: `few_shot_prompt_examples_in.json`
- **Extension**: `.json`
- **Size**: 447 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/examples/few_shot_prompt_examples_in.json`.

## Original Source

```json
{
    "_type": "few_shot",
    "input_variables": ["adjective"],
    "prefix": "Write antonyms for the following words.",
    "example_prompt": {
        "_type": "prompt",
        "input_variables": ["input", "output"],
        "template": "Input: {input}\nOutput: {output}"
    },
    "examples": [
        {"input": "happy", "output": "sad"},
        {"input": "tall", "output": "short"}
    ],
    "suffix": "Input: {adjective}\nOutput:"
}   

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/examples/few_shot_prompt_examples_in.json`

This file contains 16 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 16 lines of configuration data.

## Related Files

- **Source**: [libs/core/tests/unit_tests/examples/few_shot_prompt_examples_in.json](../../../../../libs/core/tests/unit_tests/examples/few_shot_prompt_examples_in.json)
- **Keyword Index**: [few_shot_prompt_examples_in.json_kw.md](./few_shot_prompt_examples_in.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

