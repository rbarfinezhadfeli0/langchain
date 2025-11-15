# Documentation: libs/text-splitters/tests/integration_tests/test_text_splitter.py

## File Metadata
- **Path**: `libs/text-splitters/tests/integration_tests/test_text_splitter.py`
- **Type**: .py
- **Size**: 3984 bytes (3.89 KB)
- **Lines**: 115
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Test text splitters that require an integration."""

import pytest
from transformers import GPT2TokenizerFast

from langchain_text_splitters import (
    TokenTextSplitter,
)
from langchain_text_splitters.character import CharacterTextSplitter
from langchain_text_splitters.sentence_transformers import (
    SentenceTransformersTokenTextSplitter,
)


def test_huggingface_type_check() -> None:
    """Test that type checks are done properly on input."""
    with pytest.raises(
        ValueError,
        match="Tokenizer received was not an instance of PreTrainedTokenizerBase",
    ):
        CharacterTextSplitter.from_huggingface_tokenizer("foo")  # type: ignore[arg-type]


def test_huggingface_tokenizer() -> None:
    """Test text splitter that uses a HuggingFace tokenizer."""
    tokenizer = GPT2TokenizerFast.from_pretrained("gpt2")
    text_splitter = CharacterTextSplitter.from_huggingface_tokenizer(
        tokenizer, separator=" ", chunk_size=1, chunk_overlap=0
    )
    output = text_splitter.split_text("foo bar")
    assert output == ["foo", "bar"]


def test_token_text_splitter() -> None:
    """Test no overlap."""
    splitter = TokenTextSplitter(chunk_size=5, chunk_overlap=0)
    output = splitter.split_text("abcdef" * 5)  # 10 token string
    expected_output = ["abcdefabcdefabc", "defabcdefabcdef"]
    assert output == expected_output


def test_token_text_splitter_overlap() -> None:
    """Test with overlap."""
    splitter = TokenTextSplitter(chunk_size=5, chunk_overlap=1)
    output = splitter.split_text("abcdef" * 5)  # 10 token string
    expected_output = ["abcdefabcdefabc", "abcdefabcdefabc", "abcdef"]
    assert output == expected_output


def test_token_text_splitter_from_tiktoken() -> None:
    splitter = TokenTextSplitter.from_tiktoken_encoder(model_name="gpt-3.5-turbo")
    expected_tokenizer = "cl100k_base"
    actual_tokenizer = splitter._tokenizer.name
    assert expected_tokenizer == actual_tokenizer


@pytest.mark.requires("sentence_transformers")
def test_sentence_transformers_count_tokens() -> None:
    splitter = SentenceTransformersTokenTextSplitter(
        model_name="sentence-transformers/paraphrase-albert-small-v2"
    )
    text = "Lorem ipsum"

    token_count = splitter.count_tokens(text=text)

    expected_start_stop_token_count = 2
    expected_text_token_count = 5
    expected_token_count = expected_start_stop_token_count + expected_text_token_count

    assert expected_token_count == token_count


@pytest.mark.requires("sentence_transformers")
def test_sentence_transformers_split_text() -> None:
    splitter = SentenceTransformersTokenTextSplitter(
        model_name="sentence-transformers/paraphrase-albert-small-v2"
    )
    text = "lorem ipsum"
    text_chunks = splitter.split_text(text=text)
    expected_text_chunks = [text]
    assert expected_text_chunks == text_chunks


@pytest.mark.requires("sentence_transformers")
def test_sentence_transformers_multiple_tokens() -> None:
    splitter = SentenceTransformersTokenTextSplitter(chunk_overlap=0)
    text = "Lorem "

    text_token_count_including_start_and_stop_tokens = splitter.count_tokens(text=text)
    count_start_and_end_tokens = 2
    token_multiplier = (
        count_start_and_end_tokens
        + (splitter.maximum_tokens_per_chunk - count_start_and_end_tokens)
        // (
            text_token_count_including_start_and_stop_tokens
            - count_start_and_end_tokens
        )
        + 1
    )

    # `text_to_split` does not fit in a single chunk
    text_to_embed = text * token_multiplier

    text_chunks = splitter.split_text(text=text_to_embed)

    expected_number_of_chunks = 2

    assert expected_number_of_chunks == len(text_chunks)
    actual = splitter.count_tokens(text=text_chunks[1]) - count_start_and_end_tokens
    expected = (
        token_multiplier * (text_token_count_including_start_and_stop_tokens - 2)
        - splitter.maximum_tokens_per_chunk
    )
    assert expected == actual

```

---

## High-Level Overview

**Module Description:**
Test text splitters that require an integration.

**Summary:**
- **Imports**: 5 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 8 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_huggingface_type_check()` (line 15)

Test that type checks are done properly on input.

#### `test_huggingface_tokenizer()` (line 24)

Test text splitter that uses a HuggingFace tokenizer.

#### `test_token_text_splitter()` (line 34)

Test no overlap.

#### `test_token_text_splitter_overlap()` (line 42)

Test with overlap.

#### `test_token_text_splitter_from_tiktoken()` (line 50)

#### `test_sentence_transformers_count_tokens()` (line 58)

#### `test_sentence_transformers_split_text()` (line 74)

#### `test_sentence_transformers_multiple_tokens()` (line 85)

### Dependencies

**Imported modules:**
- `langchain_text_splitters.TokenTextSplitter`
- `langchain_text_splitters.character.CharacterTextSplitter`
- `langchain_text_splitters.sentence_transformers.SentenceTransformersTokenTextSplitter`
- `pytest`
- `transformers.GPT2TokenizerFast`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/text-splitters/tests/integration_tests/test_text_splitter.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
