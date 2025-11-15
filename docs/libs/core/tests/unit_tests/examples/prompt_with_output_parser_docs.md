# Documentation: prompt_with_output_parser.json

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/prompt_with_output_parser.json`
- **Type**: .json
- **Size**: 578 bytes
- **Lines**: 20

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

## Overview

This is a configuration file in JSON format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompt_with_output_parser.json` or `libs_core_tests_unit_tests_examples_prompt_with_output_parser.json_test.py`
