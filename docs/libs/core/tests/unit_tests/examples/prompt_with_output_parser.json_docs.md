# File Documentation: libs/core/tests/unit_tests/examples/prompt_with_output_parser.json

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/prompt_with_output_parser.json`
- **Filename**: `prompt_with_output_parser.json`
- **Extension**: `.json`
- **Size**: 578 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/examples/prompt_with_output_parser.json`.

## Original Source

```json
{
    "input_variables": [
        "question",
        "student_answer"
    ],
    "output_parser": {
        "regex": "(.*?)\nScore: (.*)",
        "output_keys": [
            "answer",
            "score"
        ],
        "default_output_key": null,
        "_type": "regex_parser"
    },
    "partial_variables": {},
    "template": "Given the following question and student answer, provide a correct answer and score the student answer.\nQuestion: {question}\nStudent Answer: {student_answer}\nCorrect Answer:",
    "template_format": "f-string",
    "_type": "prompt"
}

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/examples/prompt_with_output_parser.json`

This file contains 20 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 20 lines of configuration data.

## Related Files

- **Source**: [libs/core/tests/unit_tests/examples/prompt_with_output_parser.json](../../../../../libs/core/tests/unit_tests/examples/prompt_with_output_parser.json)
- **Keyword Index**: [prompt_with_output_parser.json_kw.md](./prompt_with_output_parser.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

