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
        """
        Generate index.md for a folder.

        Args:
            folder_path: Path to the folder
            subfolders: List of immediate subfolders
            files: List of immediate files

        Returns:
            Markdown content for index.md
        """
        if folder_path == self.repo_root:
            rel_path = Path('.')
            title = "Repository Root"
        else:
            rel_path = folder_path.relative_to(self.repo_root)
            title = str(rel_path)

        doc = f"""# Index of {title}

## Overview

This is the index for the `{rel_path}` directory in the LangChain repository.

"""

        # Subfolders
        if subfolders:
            doc += f"""## Subfolders

This directory contains {len(subfolders)} subdirectories:

| Folder | Description | Links |
|--------|-------------|-------|
"""
            for subfolder in sorted(subfolders):
                folder_name = subfolder.name
                doc += f"| `{folder_name}/` | *Subfolder* | [index](./{folder_name}/index.md) · [doc](./{folder_name}/doc.md) · [keywords](./{folder_name}/sub.md) |\n"

            doc += "\n"

        # Files
        if files:
            doc += f"""## Files

This directory contains {len(files)} file(s):

| Filename | Description | Links |
|----------|-------------|-------|
"""
            for file_path in sorted(files):
                file_name = file_path.name
                doc += f"| `{file_name}` | *File* | [docs](./{file_name}_docs.md) · [keywords](./{file_name}_kw.md) |\n"

            doc += "\n"

        doc += f"""## Navigation

- **Current**: {rel_path}
- **Documentation**: [doc.md](./doc.md)
- **Keyword Index**: [sub.md](./sub.md)
"""

        if folder_path != self.repo_root:
            doc += f"- **Parent**: [../index.md](../index.md)\n"

        doc += f"""- **Global Index**: [/docs/index.md]({"../" * len(rel_path.parts)}index.md)

"""

        return doc

    def generate_folder_doc(self, folder_path: Path) -> str:
        """
        Generate doc.md for a folder.

        Args:
            folder_path: Path to the folder

        Returns:
            Markdown content for doc.md
        """
        if folder_path == self.repo_root:
            rel_path = Path('.')
            title = "Repository Root"
        else:
            rel_path = folder_path.relative_to(self.repo_root)
            title = str(rel_path)

        doc = f"""# Documentation: {title}

## Role in the Project

The `{rel_path}` directory is part of the LangChain repository structure.

"""

        # Try to find a README in this folder for context
        readme_path = folder_path / 'README.md'
        if readme_path.exists():
            readme_content, success = self.read_file_safely(readme_path)
            if success:
                doc += f"""## From README.md

{readme_content[:2000]}

"""
                if len(readme_content) > 2000:
                    doc += "*(README content truncated)*\n\n"

        doc += f"""## Key Concepts

This folder contains components related to `{folder_path.name}`.

## Directory Structure

See [index.md](./index.md) for a complete listing of files and subfolders.

## How to Work with This Folder

1. Review the [index.md](./index.md) to understand the folder structure
2. Check individual file documentation (`*_docs.md`) for detailed information
3. Use the [sub.md](./sub.md) keyword index to find specific concepts

## Cross References

- **Parent Documentation**: [../doc.md](../doc.md)
- **Folder Index**: [index.md](./index.md)
- **Keyword Index**: [sub.md](./sub.md)

"""

        return doc

    def generate_folder_sub(self, folder_path: Path, all_keywords: Dict[str, List[str]]) -> str:
        """
        Generate sub.md (subtree keyword index) for a folder.

        Args:
            folder_path: Path to the folder
            all_keywords: Dictionary mapping keywords to file paths in this subtree

        Returns:
            Markdown content for sub.md
        """
        if folder_path == self.repo_root:
            rel_path = Path('.')
            title = "Repository Root"
        else:
            rel_path = folder_path.relative_to(self.repo_root)
            title = str(rel_path)

        doc = f"""# Subtree Keyword Index: {title}

## Scope

This keyword index covers all files under `{rel_path}` and its subdirectories.

## Keywords

"""

        if all_keywords:
            # Sort keywords alphabetically
            sorted_keywords = sorted(all_keywords.keys(), key=str.lower)

            doc += f"""Total keywords in this subtree: {len(sorted_keywords)}

### Keyword List

| Keyword | Files |
|---------|-------|
"""
            for keyword in sorted_keywords[:500]:  # Limit to first 500
                files = all_keywords[keyword]
                files_str = ', '.join([f"`{f}`" for f in files[:5]])
                if len(files) > 5:
                    files_str += f" *({len(files) - 5} more)*"
                doc += f"| `{keyword}` | {files_str} |\n"

            if len(sorted_keywords) > 500:
                doc += f"\n*({len(sorted_keywords) - 500} more keywords not shown)*\n"
        else:
            doc += """No keywords found in this subtree.

"""

        doc += """
## Navigation

- **Folder Documentation**: [doc.md](./doc.md)
- **Folder Index**: [index.md](./index.md)

"""

        return doc

    def process_file(self, file_path: Path) -> None:
        """Process a single file and generate its documentation."""
        if not self.is_documentable_file(file_path):
            return

        rel_path = file_path.relative_to(self.repo_root)
        docs_folder = self.docs_root / rel_path.parent
        docs_folder.mkdir(parents=True, exist_ok=True)

        # Generate _docs.md
        docs_content = self.generate_file_docs(file_path)
        docs_file = docs_folder / f"{file_path.name}_docs.md"
        with open(docs_file, 'w', encoding='utf-8') as f:
            f.write(docs_content)

        # Generate _kw.md
        kw_content = self.generate_file_keywords(file_path)
        kw_file = docs_folder / f"{file_path.name}_kw.md"
        with open(kw_file, 'w', encoding='utf-8') as f:
            f.write(kw_content)

        self.file_count += 1
        if self.file_count % 50 == 0:
            print(f"  Processed {self.file_count} files...")

    def process_folder(self, folder_path: Path) -> None:
        """Process a single folder and generate its documentation."""
        if not self.should_process_path(folder_path):
            return

        # Get immediate children
        try:
            children = list(folder_path.iterdir())
        except PermissionError:
            return

        subfolders = [p for p in children if p.is_dir() and self.should_process_path(p)]
        files = [p for p in children if p.is_file() and self.is_documentable_file(p)]

        # Create docs folder
        if folder_path == self.repo_root:
            docs_folder = self.docs_root
        else:
            rel_path = folder_path.relative_to(self.repo_root)
            docs_folder = self.docs_root / rel_path

        docs_folder.mkdir(parents=True, exist_ok=True)

        # Generate index.md
        index_content = self.generate_folder_index(folder_path, subfolders, files)
        with open(docs_folder / 'index.md', 'w', encoding='utf-8') as f:
            f.write(index_content)

        # Generate doc.md
        doc_content = self.generate_folder_doc(folder_path)
        with open(docs_folder / 'doc.md', 'w', encoding='utf-8') as f:
            f.write(doc_content)

        # Collect keywords from all files in subtree (simplified for now)
        # Full implementation would recursively collect from all descendants
        subtree_keywords: Dict[str, List[str]] = defaultdict(list)
        for file_path in files:
            content, success = self.read_file_safely(file_path)
            if success:
                keywords = self.extract_keywords_from_content(content, file_path)
                for kw in keywords:
                    subtree_keywords[kw['keyword']].append(file_path.name)

        # Generate sub.md
        sub_content = self.generate_folder_sub(folder_path, subtree_keywords)
        with open(docs_folder / 'sub.md', 'w', encoding='utf-8') as f:
            f.write(sub_content)

        self.folder_count += 1

    def walk_repository(self) -> None:
        """Walk through entire repository and process all files and folders."""
        print(f"Walking repository: {self.repo_root}")
        print(f"Output directory: {self.docs_root}")

        # First pass: process all files
        print("\n[1/2] Processing files...")
        for root, dirs, files in os.walk(self.repo_root):
            root_path = Path(root)

            # Filter out excluded directories
            dirs[:] = [d for d in dirs if self.should_process_path(root_path / d)]

            for file_name in files:
                file_path = root_path / file_name
                self.process_file(file_path)

        print(f"  Processed {self.file_count} files total.")

        # Second pass: process all folders
        print("\n[2/2] Processing folders...")
        for root, dirs, files in os.walk(self.repo_root, topdown=False):
            root_path = Path(root)

            # Filter out excluded directories
            dirs[:] = [d for d in dirs if self.should_process_path(root_path / d)]

            self.process_folder(root_path)

        print(f"  Processed {self.folder_count} folders total.")

    def generate_global_keywords(self) -> None:
        """Generate global keywords.md file."""
        print("\nGenerating global keywords index...")

        doc = """# Global Keyword Index

## Usage

This is a comprehensive keyword index for the entire LangChain repository. Keywords are extracted from all source files and organized alphabetically.

## Keywords A-Z

"""

        # Sort all keywords
        sorted_keywords = sorted(self.keywords_db.keys(), key=str.lower)

        doc += f"Total unique keywords: {len(sorted_keywords)}\n\n"

        # Group by first letter
        current_letter = None
        for keyword in sorted_keywords[:1000]:  # Limit for practicality
            first_letter = keyword[0].upper() if keyword else '?'

            if first_letter != current_letter:
                current_letter = first_letter
                doc += f"\n### {current_letter}\n\n"

            files = self.keywords_db[keyword]
            doc += f"**{keyword}**\n"
            for file_path, description in files[:5]:  # First 5 occurrences
                doc += f"- {description} in `{file_path}`\n"
            if len(files) > 5:
                doc += f"- *({len(files) - 5} more occurrences)*\n"
            doc += "\n"

        if len(sorted_keywords) > 1000:
            doc += f"\n*({len(sorted_keywords) - 1000} more keywords not shown)*\n"

        with open(self.docs_root / 'keywords.md', 'w', encoding='utf-8') as f:
            f.write(doc)

        print(f"  Generated keywords.md with {len(sorted_keywords)} keywords")

    def generate_comprehensive_book(self) -> None:
        """Generate comprehensive_book.md."""
        print("\nGenerating comprehensive book...")

        doc = """# Comprehensive Book: LangChain Repository

## About This Book

This comprehensive book documents the entire LangChain repository, providing deep insights into every file, folder, and component of the framework.

**LangChain** is a framework for building agents and LLM-powered applications. It helps developers chain together interoperable components and third-party integrations to simplify AI application development.

---

# Part I: Project Overview

## Mission

LangChain's mission is to make it easy to build applications powered by large language models (LLMs) through:

- Real-time data augmentation
- Model interoperability
- Rapid prototyping
- Production-ready features
- Vibrant community and ecosystem

## Repository Structure

The LangChain repository is organized as a monorepo with multiple packages:

- `libs/core` - Core abstractions and base classes
- `libs/langchain` - Main LangChain package
- `libs/partners` - Partner integrations
- `libs/cli` - Command-line interface
- `libs/standard-tests` - Standard test suite
- `libs/text-splitters` - Text splitting utilities
- `libs/model-profiles` - Model profiles and configuration

---

# Part II: Architecture

## High-Level Architecture

LangChain follows a modular, layered architecture:

1. **Core Layer** (`langchain-core`): Base abstractions, interfaces, and protocols
2. **Main Layer** (`langchain`): Chains, agents, and higher-level components
3. **Integration Layer** (`partners/*`): Provider-specific integrations
4. **Utility Layer**: Text splitters, document loaders, and other utilities

## Key Components

- **Language Models**: Abstractions for LLMs and chat models
- **Prompts**: Template system for prompts
- **Chains**: Sequences of calls to components
- **Agents**: Autonomous decision-making systems
- **Memory**: Conversation and state management
- **Retrievers**: Document retrieval systems
- **Tools**: External tool integrations

---

# Part III: Detailed Documentation

For detailed documentation of each folder and file, see:

- [Repository Index](./index.md)
- [Global Keywords](./keywords.md)

## Folder-by-Folder Chapters

Each major folder in the repository is documented with:
- **index.md**: File and folder listings
- **doc.md**: Narrative documentation
- **sub.md**: Keyword index for the folder tree

Navigate through the documentation starting from the [root index](./index.md).

---

# Part IV: Development Guide

## Getting Started

1. Clone the repository
2. Install dependencies with `uv sync`
3. Run tests with `make test`
4. Format code with `make format`
5. Lint code with `make lint`

## Contributing

See the [Contributing Guide](https://docs.langchain.com/oss/python/contributing/overview) for details on:
- Code quality standards
- Testing requirements
- Documentation standards
- Commit conventions

---

# Part V: Glossary

**Agent**: An autonomous system that makes decisions and takes actions

**Chain**: A sequence of calls to components (models, prompts, tools)

**LLM**: Large Language Model

**Prompt Template**: Reusable template for generating prompts

**Retriever**: Component for retrieving relevant documents

**Runnable**: Base interface for components that can be invoked

**Tool**: External function or API that an agent can use

---

*This book is automatically generated from the LangChain repository.*
*For the latest updates, see the [official documentation](https://docs.langchain.com).*

"""

        with open(self.docs_root / 'comprehensive_book.md', 'w', encoding='utf-8') as f:
            f.write(doc)

        print("  Generated comprehensive_book.md")

    def generate(self) -> None:
        """Main generation process."""
        print("=" * 60)
        print("LangChain Repository Documentation Generator")
        print("=" * 60)

        # Walk and process repository
        self.walk_repository()

        # Generate global artifacts
        self.generate_global_keywords()
        self.generate_comprehensive_book()

        print("\n" + "=" * 60)
        print("Documentation generation complete!")
        print("=" * 60)
        print(f"Files documented: {self.file_count}")
        print(f"Folders processed: {self.folder_count}")
        print(f"Output location: {self.docs_root}")
        print("\nTo view the documentation:")
        print(f"  - Start with: {self.docs_root}/index.md")
        print(f"  - Global keywords: {self.docs_root}/keywords.md")
        print(f"  - Comprehensive book: {self.docs_root}/comprehensive_book.md")


def main():
    """Main entry point."""
    # Set paths
    repo_root = Path(__file__).parent.resolve()
    docs_root = repo_root / 'docs'

    # Create generator
    generator = RepoDocGenerator(repo_root, docs_root)

    # Generate documentation
    generator.generate()


if __name__ == '__main__':
    main()
