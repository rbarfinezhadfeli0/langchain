# File Documentation: generate_docs.py

## File Metadata

- **Path**: `generate_docs.py`
- **Filename**: `generate_docs.py`
- **Extension**: `.py`
- **Size**: 31,731 bytes
- **Last Modified**: 1763175314.8291864

## Purpose

This file is part of the LangChain repository at `generate_docs.py`.

## Original Source

```py
#!/usr/bin/env python3
"""
Comprehensive Repository Documentation Generator

This script generates exhaustive documentation for the entire repository,
creating:
- Per-file documentation (_docs.md, _kw.md)
- Per-folder documentation (index.md, doc.md, sub.md)
- Global artifacts (comprehensive_book.md, keywords.md, index.md)
"""

import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple
from collections import defaultdict
import mimetypes


class RepoDocGenerator:
    """Main documentation generator for repository."""

    def __init__(self, repo_root: Path, docs_root: Path):
        """
        Initialize the documentation generator.

        Args:
            repo_root: Path to repository root
            docs_root: Path to documentation output directory
        """
        self.repo_root = Path(repo_root).resolve()
        self.docs_root = Path(docs_root).resolve()
        self.keywords_db: Dict[str, List[Tuple[str, str]]] = defaultdict(list)
        self.file_count = 0
        self.folder_count = 0

        # Files and directories to exclude
        self.exclude_dirs = {'.git', '__pycache__', 'node_modules', '.venv',
                            'venv', 'build', 'dist', '.eggs', '*.egg-info',
                            'docs'}  # Don't document the docs directory
        self.exclude_files = {'.DS_Store', 'Thumbs.db'}

        # Documentable file extensions
        self.documentable_extensions = {
            '.py', '.md', '.txt', '.json', '.yaml', '.yml', '.toml',
            '.sh', '.bash', '.js', '.ts', '.tsx', '.jsx', '.html',
            '.css', '.scss', '.xml', '.ini', '.cfg', '.conf',
            '.Dockerfile', '.gitignore', '.gitattributes', '.editorconfig',
            '.lock', '.sql', '.graphql', '.proto'
        }

    def should_process_path(self, path: Path) -> bool:
        """Check if a path should be processed."""
        # Skip if in exclude dirs
        for part in path.parts:
            if part in self.exclude_dirs or part.startswith('.') and part not in {'.github', '.vscode', '.devcontainer'}:
                return False

        # Skip if excluded file
        if path.name in self.exclude_files:
            return False

        return True

    def is_documentable_file(self, file_path: Path) -> bool:
        """Check if file should be documented."""
        if not self.should_process_path(file_path):
            return False

        # Check extension
        if file_path.suffix in self.documentable_extensions:
            return True

        # Check if it's a text file by name (Makefile, Dockerfile, etc.)
        if file_path.name in {'Makefile', 'Dockerfile', 'LICENSE', 'CITATION'}:
            return True

        # Check if filename has no extension but is likely text
        if not file_path.suffix and file_path.is_file():
            try:
                with open(file_path, 'rb') as f:
                    chunk = f.read(1024)
                    # Simple heuristic: if mostly printable ASCII, it's text
                    text_chars = sum(1 for b in chunk if 32 <= b < 127 or b in {9, 10, 13})
                    return text_chars / len(chunk) > 0.85 if chunk else False
            except:
                return False

        return False

    def read_file_safely(self, file_path: Path) -> Tuple[str, bool]:
        """
        Read file content safely.

        Returns:
            Tuple of (content, success)
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read(), True
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read(), True
            except Exception as e:
                return f"[Error reading file: {e}]", False
        except Exception as e:
            return f"[Error reading file: {e}]", False

    def extract_keywords_from_content(self, content: str, file_path: Path) -> List[Dict[str, str]]:
        """
        Extract keywords from file content.

        Args:
            content: File content
            file_path: Path to the file

        Returns:
            List of keyword dictionaries with 'keyword' and 'description'
        """
        keywords = []
        extension = file_path.suffix

        # Python-specific keyword extraction
        if extension == '.py':
            # Class definitions
            for match in re.finditer(r'class\s+(\w+)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'description': f'Python class definition'
                })

            # Function/method definitions
            for match in re.finditer(r'def\s+(\w+)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'description': f'Python function/method'
                })

            # Import statements
            for match in re.finditer(r'(?:from|import)\s+([\w.]+)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'description': f'Python import'
                })

        # JavaScript/TypeScript keyword extraction
        elif extension in {'.js', '.ts', '.tsx', '.jsx'}:
            # Class definitions
            for match in re.finditer(r'class\s+(\w+)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'description': f'JavaScript/TypeScript class'
                })

            # Function definitions
            for match in re.finditer(r'(?:function\s+(\w+)|const\s+(\w+)\s*=\s*(?:async\s+)?\()', content):
                func_name = match.group(1) or match.group(2)
                if func_name:
                    keywords.append({
                        'keyword': func_name,
                        'description': f'JavaScript/TypeScript function'
                    })

        # Extract ALLCAPS constants
        for match in re.finditer(r'\b([A-Z][A-Z0-9_]{2,})\b', content):
            keyword = match.group(1)
            if keyword not in {'TODO', 'FIXME', 'NOTE', 'WARNING', 'ERROR'}:
                keywords.append({
                    'keyword': keyword,
                    'description': 'Constant or configuration key'
                })

        # Extract camelCase/PascalCase identifiers
        for match in re.finditer(r'\b([A-Z][a-z]+(?:[A-Z][a-z]+)+)\b', content):
            keywords.append({
                'keyword': match.group(1),
                'description': 'PascalCase identifier'
            })

        return keywords

    def generate_file_docs(self, file_path: Path) -> str:
        """
        Generate comprehensive documentation for a single file.

        Args:
            file_path: Path to the file

        Returns:
            Markdown content for _docs.md
        """
        rel_path = file_path.relative_to(self.repo_root)
        content, success = self.read_file_safely(file_path)

        # Calculate relative path back to repo root
        depth = len(rel_path.parts) - 1
        back_to_root = '../' * depth if depth > 0 else './'

        doc = f"""# File Documentation: {rel_path}

## File Metadata

- **Path**: `{rel_path}`
- **Filename**: `{file_path.name}`
- **Extension**: `{file_path.suffix or 'none'}`
- **Size**: {file_path.stat().st_size:,} bytes
- **Last Modified**: {Path(file_path).stat().st_mtime}

## Purpose

This file is part of the LangChain repository at `{rel_path}`.

"""

        if not success:
            doc += f"""## Reading Error

{content}

This file could not be read successfully. It may be binary or use an unsupported encoding.

"""
            return doc

        # Add source content
        lines = content.split('\n')
        preview_lines = min(len(lines), 500)  # First 500 lines

        doc += f"""## Original Source

```{file_path.suffix[1:] if file_path.suffix else 'text'}
{chr(10).join(lines[:preview_lines])}
```

"""

        if len(lines) > preview_lines:
            doc += f"*(Showing first {preview_lines} of {len(lines)} lines)*\n\n"

        # High-level overview
        doc += f"""## High-Level Overview

**File**: `{rel_path}`

This file contains {len(lines):,} lines of code/content.

"""

        # Extension-specific analysis
        if file_path.suffix == '.py':
            doc += self._analyze_python_file(content, file_path)
        elif file_path.suffix in {'.md', '.txt'}:
            doc += self._analyze_text_file(content, file_path)
        elif file_path.suffix in {'.json', '.yaml', '.yml', '.toml'}:
            doc += self._analyze_config_file(content, file_path)
        elif file_path.suffix in {'.js', '.ts', '.tsx', '.jsx'}:
            doc += self._analyze_javascript_file(content, file_path)
        else:
            doc += self._analyze_generic_file(content, file_path)

        # Related files section
        doc += f"""## Related Files

- **Source**: [{rel_path}]({back_to_root}{rel_path})
- **Keyword Index**: [{file_path.name}_kw.md](./{file_path.name}_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

"""

        return doc

    def _analyze_python_file(self, content: str, file_path: Path) -> str:
        """Analyze Python file and generate detailed documentation."""
        doc = """### Python File Analysis

"""

        # Find imports
        imports = re.findall(r'^(?:from|import)\s+(.+)$', content, re.MULTILINE)
        if imports:
            doc += f"""#### Imports

This file imports from the following modules:

"""
            for imp in imports[:20]:  # Limit to first 20
                doc += f"- `{imp.strip()}`\n"

            if len(imports) > 20:
                doc += f"\n*({len(imports) - 20} more imports not shown)*\n"
            doc += "\n"

        # Find classes
        classes = re.findall(r'^class\s+(\w+)(?:\([^)]*\))?:', content, re.MULTILINE)
        if classes:
            doc += f"""#### Classes

This file defines the following classes:

"""
            for cls in classes:
                doc += f"- `{cls}`\n"
            doc += "\n"

        # Find functions
        functions = re.findall(r'^def\s+(\w+)\s*\(([^)]*)\)', content, re.MULTILINE)
        if functions:
            doc += f"""#### Functions

This file defines the following functions:

"""
            for func_name, params in functions[:30]:  # Limit to first 30
                doc += f"- `{func_name}({params})`\n"

            if len(functions) > 30:
                doc += f"\n*({len(functions) - 30} more functions not shown)*\n"
            doc += "\n"

        # Find docstrings
        docstrings = re.findall(r'"""([^"]{20,}?)"""', content, re.DOTALL)
        if docstrings:
            doc += f"""#### Documentation

This file contains {len(docstrings)} docstring(s) providing inline documentation.

"""

        return doc

    def _analyze_text_file(self, content: str, file_path: Path) -> str:
        """Analyze text/markdown file."""
        doc = """### Text File Analysis

"""

        lines = content.split('\n')
        doc += f"""This text file contains {len(lines):,} lines.

"""

        # Check for markdown headers
        if file_path.suffix == '.md':
            headers = re.findall(r'^(#{1,6})\s+(.+)$', content, re.MULTILINE)
            if headers:
                doc += f"""#### Markdown Structure

This markdown file contains the following sections:

"""
                for level, title in headers[:20]:
                    indent = '  ' * (len(level) - 1)
                    doc += f"{indent}- {title}\n"

                if len(headers) > 20:
                    doc += f"\n*({len(headers) - 20} more headers not shown)*\n"
                doc += "\n"

        # Count words
        words = len(re.findall(r'\b\w+\b', content))
        doc += f"""This file contains approximately {words:,} words.

"""

        return doc

    def _analyze_config_file(self, content: str, file_path: Path) -> str:
        """Analyze configuration file."""
        doc = """### Configuration File Analysis

"""

        doc += f"""This is a configuration file in `{file_path.suffix}` format.

"""

        lines = content.split('\n')
        doc += f"""The file contains {len(lines):,} lines of configuration data.

"""

        return doc

    def _analyze_javascript_file(self, content: str, file_path: Path) -> str:
        """Analyze JavaScript/TypeScript file."""
        doc = """### JavaScript/TypeScript File Analysis

"""

        # Find imports
        imports = re.findall(r'^import\s+.*?from\s+[\'"](.+?)[\'"]', content, re.MULTILINE)
        if imports:
            doc += f"""#### Imports

This file imports from:

"""
            for imp in imports[:20]:
                doc += f"- `{imp}`\n"

            if len(imports) > 20:
                doc += f"\n*({len(imports) - 20} more imports not shown)*\n"
            doc += "\n"

        return doc

    def _analyze_generic_file(self, content: str, file_path: Path) -> str:
        """Analyze generic file."""
        lines = content.split('\n')
        return f"""### File Analysis

This file contains {len(lines):,} lines.

"""

    def generate_file_keywords(self, file_path: Path) -> str:
        """
        Generate keyword index for a single file.

        Args:
            file_path: Path to the file

        Returns:
            Markdown content for _kw.md
        """
        rel_path = file_path.relative_to(self.repo_root)
        content, success = self.read_file_safely(file_path)

        # Calculate relative path back to repo root
        depth = len(rel_path.parts) - 1
        back_to_root = '../' * depth if depth > 0 else './'

        doc = f"""# Keyword Map: {rel_path}

## File Path and Links

- **Source File**: [{rel_path}]({back_to_root}{rel_path})
- **Documentation**: [{file_path.name}_docs.md](./{file_path.name}_docs.md)
- **Parent Folder**: [index.md](./index.md)

## Keywords

"""

        if not success:
            doc += f"""No keywords could be extracted (file read error).

"""
            return doc

        keywords = self.extract_keywords_from_content(content, file_path)

        # Deduplicate keywords
        seen = set()
        unique_keywords = []
        for kw in keywords:
            if kw['keyword'] not in seen:
                seen.add(kw['keyword'])
                unique_keywords.append(kw)

        # Sort alphabetically
        unique_keywords.sort(key=lambda x: x['keyword'].lower())

        if unique_keywords:
            doc += f"""This file contains {len(unique_keywords)} unique keywords:

| Keyword | Description | Link |
|---------|-------------|------|
"""
            for kw in unique_keywords[:200]:  # Limit to first 200
                doc += f"| `{kw['keyword']}` | {kw['description']} | [docs](./{file_path.name}_docs.md) |\n"

                # Add to global keyword database
                self.keywords_db[kw['keyword']].append((str(rel_path), kw['description']))

            if len(unique_keywords) > 200:
                doc += f"\n*({len(unique_keywords) - 200} more keywords not shown)*\n"
        else:
            doc += """No keywords were automatically extracted from this file.

"""

        doc += f"""
## Keyword Categories

Keywords in this file include:

- **Definitions**: Classes, functions, and other defined symbols
- **Imports**: External dependencies and modules
- **Constants**: Configuration values and constants
- **Identifiers**: Other significant identifiers

"""

        return doc

    def generate_folder_index(self, folder_path: Path, subfolders: List[Path], files: List[Path]) -> str:
```

*(Showing first 500 of 1017 lines)*

## High-Level Overview

**File**: `generate_docs.py`

This file contains 1,017 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `re`
- `sys`
- `pathlib import Path`
- `typing import Dict, List, Set, Tuple`
- `collections import defaultdict`
- `mimetypes`

#### Classes

This file defines the following classes:

- `RepoDocGenerator`

#### Functions

This file defines the following functions:

- `main()`

#### Documentation

This file contains 61 docstring(s) providing inline documentation.

## Related Files

- **Source**: [generate_docs.py](./generate_docs.py)
- **Keyword Index**: [generate_docs.py_kw.md](./generate_docs.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

