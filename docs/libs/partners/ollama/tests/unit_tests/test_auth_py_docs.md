# Documentation: libs/partners/ollama/tests/unit_tests/test_auth.py

## File Metadata
- **Path**: `libs/partners/ollama/tests/unit_tests/test_auth.py`
- **Type**: .py
- **Size**: 9499 bytes (9.28 KB)
- **Lines**: 232
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Test URL authentication parsing functionality."""

import base64
from unittest.mock import MagicMock, patch

from langchain_ollama._utils import parse_url_with_auth
from langchain_ollama.chat_models import ChatOllama
from langchain_ollama.embeddings import OllamaEmbeddings
from langchain_ollama.llms import OllamaLLM

MODEL_NAME = "llama3.1"


class TestParseUrlWithAuth:
    """Test the parse_url_with_auth utility function."""

    def test_parse_url_with_auth_none_input(self) -> None:
        """Test that None input returns None, None."""
        result = parse_url_with_auth(None)
        assert result == (None, None)

    def test_parse_url_with_auth_no_credentials(self) -> None:
        """Test URLs without authentication credentials."""
        url = "https://ollama.example.com:11434/path?query=param"
        result = parse_url_with_auth(url)
        assert result == (url, None)

    def test_parse_url_with_auth_with_credentials(self) -> None:
        """Test URLs with authentication credentials."""
        url = "https://user:password@ollama.example.com:11434"
        cleaned_url, headers = parse_url_with_auth(url)

        expected_url = "https://ollama.example.com:11434"
        expected_credentials = base64.b64encode(b"user:password").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        assert cleaned_url == expected_url
        assert headers == expected_headers

    def test_parse_url_with_auth_with_path_and_query(self) -> None:
        """Test URLs with auth, path, and query parameters."""
        url = "https://user:pass@ollama.example.com:11434/api/v1?timeout=30"
        cleaned_url, headers = parse_url_with_auth(url)

        expected_url = "https://ollama.example.com:11434/api/v1?timeout=30"
        expected_credentials = base64.b64encode(b"user:pass").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        assert cleaned_url == expected_url
        assert headers == expected_headers

    def test_parse_url_with_auth_special_characters(self) -> None:
        """Test URLs with special characters in credentials."""
        url = "https://user%40domain:p%40ssw0rd@ollama.example.com:11434"
        cleaned_url, headers = parse_url_with_auth(url)

        expected_url = "https://ollama.example.com:11434"
        # Note: URL parsing handles percent-encoding automatically
        expected_credentials = base64.b64encode(b"user@domain:p@ssw0rd").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        assert cleaned_url == expected_url
        assert headers == expected_headers

    def test_parse_url_with_auth_only_username(self) -> None:
        """Test URLs with only username (no password)."""
        url = "https://user@ollama.example.com:11434"
        cleaned_url, headers = parse_url_with_auth(url)

        expected_url = "https://ollama.example.com:11434"
        expected_credentials = base64.b64encode(b"user:").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        assert cleaned_url == expected_url
        assert headers == expected_headers

    def test_parse_url_with_auth_empty_password(self) -> None:
        """Test URLs with empty password."""
        url = "https://user:@ollama.example.com:11434"
        cleaned_url, headers = parse_url_with_auth(url)

        expected_url = "https://ollama.example.com:11434"
        expected_credentials = base64.b64encode(b"user:").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        assert cleaned_url == expected_url
        assert headers == expected_headers


class TestChatOllamaUrlAuth:
    """Test URL authentication integration with ChatOllama."""

    @patch("langchain_ollama.chat_models.Client")
    @patch("langchain_ollama.chat_models.AsyncClient")
    def test_chat_ollama_url_auth_integration(
        self, mock_async_client: MagicMock, mock_client: MagicMock
    ) -> None:
        """Test that ChatOllama properly handles URL authentication."""
        url_with_auth = "https://user:password@ollama.example.com:11434"

        ChatOllama(
            model=MODEL_NAME,
            base_url=url_with_auth,
        )

        # Verify the clients were called with cleaned URL and auth headers
        expected_url = "https://ollama.example.com:11434"
        expected_credentials = base64.b64encode(b"user:password").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        mock_client.assert_called_once_with(host=expected_url, headers=expected_headers)
        mock_async_client.assert_called_once_with(
            host=expected_url, headers=expected_headers
        )

    @patch("langchain_ollama.chat_models.Client")
    @patch("langchain_ollama.chat_models.AsyncClient")
    def test_chat_ollama_url_auth_with_existing_headers(
        self, mock_async_client: MagicMock, mock_client: MagicMock
    ) -> None:
        """Test that URL auth headers merge with existing headers."""
        url_with_auth = "https://user:password@ollama.example.com:11434"
        existing_headers = {"User-Agent": "test-agent", "X-Custom": "value"}

        ChatOllama(
            model=MODEL_NAME,
            base_url=url_with_auth,
            client_kwargs={"headers": existing_headers},
        )

        # Verify headers are merged
        expected_url = "https://ollama.example.com:11434"
        expected_credentials = base64.b64encode(b"user:password").decode()
        expected_headers = {
            **existing_headers,
            "Authorization": f"Basic {expected_credentials}",
        }

        mock_client.assert_called_once_with(host=expected_url, headers=expected_headers)
        mock_async_client.assert_called_once_with(
            host=expected_url, headers=expected_headers
        )


class TestOllamaLLMUrlAuth:
    """Test URL authentication integration with OllamaLLM."""

    @patch("langchain_ollama.llms.Client")
    @patch("langchain_ollama.llms.AsyncClient")
    def test_ollama_llm_url_auth_integration(
        self, mock_async_client: MagicMock, mock_client: MagicMock
    ) -> None:
        """Test that OllamaLLM properly handles URL authentication."""
        url_with_auth = "https://user:password@ollama.example.com:11434"

        OllamaLLM(
            model=MODEL_NAME,
            base_url=url_with_auth,
        )

        expected_url = "https://ollama.example.com:11434"
        expected_credentials = base64.b64encode(b"user:password").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        mock_client.assert_called_once_with(host=expected_url, headers=expected_headers)
        mock_async_client.assert_called_once_with(
            host=expected_url, headers=expected_headers
        )


class TestOllamaEmbeddingsUrlAuth:
    """Test URL authentication integration with OllamaEmbeddings."""

    @patch("langchain_ollama.embeddings.Client")
    @patch("langchain_ollama.embeddings.AsyncClient")
    def test_ollama_embeddings_url_auth_integration(
        self, mock_async_client: MagicMock, mock_client: MagicMock
    ) -> None:
        """Test that OllamaEmbeddings properly handles URL authentication."""
        url_with_auth = "https://user:password@ollama.example.com:11434"

        OllamaEmbeddings(
            model=MODEL_NAME,
            base_url=url_with_auth,
        )

        expected_url = "https://ollama.example.com:11434"
        expected_credentials = base64.b64encode(b"user:password").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        mock_client.assert_called_once_with(host=expected_url, headers=expected_headers)
        mock_async_client.assert_called_once_with(
            host=expected_url, headers=expected_headers
        )


class TestUrlAuthEdgeCases:
    """Test edge cases and error conditions for URL authentication."""

    def test_parse_url_with_auth_malformed_url(self) -> None:
        """Test behavior with malformed URLs."""
        malformed_url = "not-a-valid-url"
        result = parse_url_with_auth(malformed_url)
        # Shouldn't return a URL as it wouldn't parse correctly or reach a server
        assert result == (None, None)

    def test_parse_url_with_auth_no_port(self) -> None:
        """Test URLs without explicit port numbers."""
        url = "https://user:password@ollama.example.com"
        cleaned_url, headers = parse_url_with_auth(url)

        expected_url = "https://ollama.example.com"
        expected_credentials = base64.b64encode(b"user:password").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        assert cleaned_url == expected_url
        assert headers == expected_headers

    def test_parse_url_with_auth_complex_password(self) -> None:
        """Test with complex passwords containing special characters."""
        # Test password with colon, which is the delimiter
        url = "https://user:pass:word@ollama.example.com:11434"
        cleaned_url, headers = parse_url_with_auth(url)

        expected_url = "https://ollama.example.com:11434"
        # The parser should handle the first colon as the separator
        expected_credentials = base64.b64encode(b"user:pass:word").decode()
        expected_headers = {"Authorization": f"Basic {expected_credentials}"}

        assert cleaned_url == expected_url
        assert headers == expected_headers

```

---

## High-Level Overview

**Module Description:**
Test URL authentication parsing functionality.

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 5 class definitions
- **Functions**: 14 function definitions

---

## Detailed Walkthrough

### Classes

#### `TestParseUrlWithAuth` (line 14)

Test the parse_url_with_auth utility function.

**Methods**: `test_parse_url_with_auth_none_input`, `test_parse_url_with_auth_no_credentials`, `test_parse_url_with_auth_with_credentials`, `test_parse_url_with_auth_with_path_and_query`, `test_parse_url_with_auth_special_characters`, `test_parse_url_with_auth_only_username`, `test_parse_url_with_auth_empty_password`

#### `TestChatOllamaUrlAuth` (line 90)

Test URL authentication integration with ChatOllama.

**Methods**: `test_chat_ollama_url_auth_integration`, `test_chat_ollama_url_auth_with_existing_headers`

#### `TestOllamaLLMUrlAuth` (line 145)

Test URL authentication integration with OllamaLLM.

**Methods**: `test_ollama_llm_url_auth_integration`

#### `TestOllamaEmbeddingsUrlAuth` (line 171)

Test URL authentication integration with OllamaEmbeddings.

**Methods**: `test_ollama_embeddings_url_auth_integration`

#### `TestUrlAuthEdgeCases` (line 197)

Test edge cases and error conditions for URL authentication.

**Methods**: `test_parse_url_with_auth_malformed_url`, `test_parse_url_with_auth_no_port`, `test_parse_url_with_auth_complex_password`

### Functions

#### `test_parse_url_with_auth_none_input(self)` (line 17)

Test that None input returns None, None.

#### `test_parse_url_with_auth_no_credentials(self)` (line 22)

Test URLs without authentication credentials.

#### `test_parse_url_with_auth_with_credentials(self)` (line 28)

Test URLs with authentication credentials.

#### `test_parse_url_with_auth_with_path_and_query(self)` (line 40)

Test URLs with auth, path, and query parameters.

#### `test_parse_url_with_auth_special_characters(self)` (line 52)

Test URLs with special characters in credentials.

#### `test_parse_url_with_auth_only_username(self)` (line 65)

Test URLs with only username (no password).

#### `test_parse_url_with_auth_empty_password(self)` (line 77)

Test URLs with empty password.

#### `test_chat_ollama_url_auth_integration(self, mock_async_client, mock_client)` (line 95)

Test that ChatOllama properly handles URL authentication.

#### `test_chat_ollama_url_auth_with_existing_headers(self, mock_async_client, mock_client)` (line 118)

Test that URL auth headers merge with existing headers.

#### `test_ollama_llm_url_auth_integration(self, mock_async_client, mock_client)` (line 150)

Test that OllamaLLM properly handles URL authentication.

#### `test_ollama_embeddings_url_auth_integration(self, mock_async_client, mock_client)` (line 176)

Test that OllamaEmbeddings properly handles URL authentication.

#### `test_parse_url_with_auth_malformed_url(self)` (line 200)

Test behavior with malformed URLs.

#### `test_parse_url_with_auth_no_port(self)` (line 207)

Test URLs without explicit port numbers.

#### `test_parse_url_with_auth_complex_password(self)` (line 219)

Test with complex passwords containing special characters.

### Dependencies

**Imported modules:**
- `base64`
- `langchain_ollama._utils.parse_url_with_auth`
- `langchain_ollama.chat_models.ChatOllama`
- `langchain_ollama.embeddings.OllamaEmbeddings`
- `langchain_ollama.llms.OllamaLLM`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/partners/ollama/tests/unit_tests/test_auth.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
