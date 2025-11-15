# Documentation: few_shot_prompt_examples_in.json

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/few_shot_prompt_examples_in.json`
- **Type**: .json
- **Size**: 447 bytes
- **Lines**: 16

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

## Overview

This is a configuration file in JSON format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_few_shot_prompt_examples_in.json` or `libs_core_tests_unit_tests_examples_few_shot_prompt_examples_in.json_test.py`
