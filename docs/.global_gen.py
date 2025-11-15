#!/usr/bin/env python3
"""Generate global documentation artifacts."""
import os
import json
import re
from pathlib import Path
from collections import defaultdict
from typing import Dict, List

REPO_ROOT = Path("/home/user/langchain")
DOCS_ROOT = REPO_ROOT / "docs"


def create_global_keywords() -> str:
    """Create global keywords.md merging all keywords."""
    print("Creating global keywords index...")
    lines = []

    lines.append("# Global Keyword Index")
    lines.append("")
    lines.append("This file contains all keywords extracted from the entire repository,")
    lines.append("organized alphabetically with links to their source files.")
    lines.append("")

    # Collect all keywords from all _kw.md files
    all_keywords = defaultdict(list)

    kw_files = list(DOCS_ROOT.rglob("*_kw.md"))
    print(f"Processing {len(kw_files)} keyword files...")

    lines.append(f"**Total keyword files**: {len(kw_files)}")
    lines.append("")

    for i, kw_file in enumerate(kw_files):
        if i % 100 == 0 and i > 0:
            print(f"  Processed {i}/{len(kw_files)} keyword files")

        try:
            rel_path = kw_file.relative_to(DOCS_ROOT)
            with open(kw_file, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract keywords
            keyword_pattern = r'^###\s+(.+?)$'
            keywords = re.findall(keyword_pattern, content, re.MULTILINE)

            for keyword in keywords:
                all_keywords[keyword].append(str(rel_path))

        except Exception as e:
            continue

    print(f"Found {len(all_keywords)} unique keywords")

    # Write alphabetically
    lines.append("## Keywords by Letter")
    lines.append("")

    current_letter = ''
    keyword_count = 0

    for keyword in sorted(all_keywords.keys()):
        keyword_count += 1

        # Limit total keywords to keep file manageable
        if keyword_count > 1000:
            lines.append("")
            lines.append(f"*... and {len(all_keywords) - 1000} more keywords*")
            break

        # Add letter header
        first_letter = keyword[0].upper() if keyword else '#'
        if first_letter != current_letter:
            current_letter = first_letter
            lines.append(f"## {current_letter}")
            lines.append("")

        sources = all_keywords[keyword]
        lines.append(f"### {keyword}")
        lines.append(f"- Found in {len(sources)} file(s)")

        # List first few sources
        for source in sources[:3]:
            lines.append(f"  - `{source}`")

        if len(sources) > 3:
            lines.append(f"  - ... and {len(sources) - 3} more")

        lines.append("")

    return '\n'.join(lines)


def create_global_index() -> str:
    """Create root index.md."""
    print("Creating global index...")
    lines = []

    lines.append("# LangChain Repository Documentation")
    lines.append("")
    lines.append("Complete documentation for the LangChain repository.")
    lines.append("")

    # Stats
    all_docs = list(DOCS_ROOT.rglob("*.md"))
    doc_files = [f for f in all_docs if f.name.endswith('_docs.md')]
    kw_files = [f for f in all_docs if f.name.endswith('_kw.md')]

    lines.append("## Documentation Statistics")
    lines.append("")
    lines.append(f"- Total documentation files: {len(all_docs):,}")
    lines.append(f"- File documentation: {len(doc_files):,}")
    lines.append(f"- Keyword indices: {len(kw_files):,}")
    lines.append("")

    # Main sections
    lines.append("## Main Documentation Sections")
    lines.append("")
    lines.append("- [Comprehensive Book](./comprehensive_book.md) - Complete repository documentation in book format")
    lines.append("- [Global Keywords](./keywords.md) - Alphabetical index of all keywords")
    lines.append("- [Root Directory](./doc.md) - Repository root documentation")
    lines.append("- [Verification Report](./verification_report.md) - Documentation validation results")
    lines.append("")

    # Top-level directories
    lines.append("## Repository Structure")
    lines.append("")

    root_dirs = sorted([d for d in DOCS_ROOT.iterdir() if d.is_dir() and not d.name.startswith('.')])

    for dir in root_dirs:
        dir_name = dir.name
        lines.append(f"### [{dir_name}/](./{dir_name}/index.md)")
        lines.append("")

        # Get doc.md summary
        doc_file = dir / "doc.md"
        if doc_file.exists():
            try:
                with open(doc_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                # Extract first paragraph after ## Purpose
                match = re.search(r'##\s+Purpose\s*\n\s*\n(.+?)(?:\n\n|$)', content, re.DOTALL)
                if match:
                    summary = match.group(1).strip()
                    lines.append(summary)
                    lines.append("")
            except Exception:
                pass

    return '\n'.join(lines)


def create_comprehensive_book() -> str:
    """Create comprehensive book from all documentation."""
    print("Creating comprehensive book...")
    lines = []

    lines.append("# LangChain: Complete Repository Documentation")
    lines.append("")
    lines.append("This comprehensive book contains the complete documentation for the LangChain repository.")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Table of contents
    lines.append("# Table of Contents")
    lines.append("")
    lines.append("1. [Introduction](#introduction)")
    lines.append("2. [Repository Structure](#repository-structure)")
    lines.append("3. [Modules](#modules)")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Introduction
    lines.append("# Introduction")
    lines.append("")
    lines.append("LangChain is a framework for developing applications powered by language models.")
    lines.append("")

    # Add manifest info
    manifest_file = DOCS_ROOT / "manifest.json"
    if manifest_file.exists():
        with open(manifest_file, 'r') as f:
            manifest = json.load(f)
            lines.append("## Repository Information")
            lines.append("")
            lines.append(f"- **Commit**: `{manifest.get('repo_fingerprint', 'unknown')}`")
            lines.append(f"- **Total Files**: {manifest.get('total_files_scanned', 0):,}")
            lines.append(f"- **Total Size**: {manifest.get('total_size_bytes', 0) / 1024 / 1024:.2f} MB")
            lines.append("")

    lines.append("---")
    lines.append("")

    # Repository structure
    lines.append("# Repository Structure")
    lines.append("")

    root_dirs = sorted([d for d in DOCS_ROOT.iterdir() if d.is_dir() and not d.name.startswith('.')])

    chapter_num = 1
    for root_dir in root_dirs[:20]:  # Limit to first 20 top-level dirs
        lines.append(f"## Chapter {chapter_num}: {root_dir.name}")
        lines.append("")

        # Include the doc.md content
        doc_file = root_dir / "doc.md"
        if doc_file.exists():
            try:
                with open(doc_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    # Remove the title (first line)
                    content_lines = content.split('\n')[2:]  # Skip title and empty line
                    lines.extend(content_lines)
                    lines.append("")
            except Exception:
                pass

        # List key files
        doc_files = sorted(list(root_dir.glob("*_docs.md")))
        if doc_files:
            lines.append(f"### Key Files in {root_dir.name}")
            lines.append("")
            for doc_file in doc_files[:10]:  # Limit to 10 files
                file_name = doc_file.stem.replace('_docs', '')
                rel_path = doc_file.relative_to(DOCS_ROOT)
                lines.append(f"- `{file_name}` - See [{rel_path}](./{rel_path})")
            if len(doc_files) > 10:
                lines.append(f"- ... and {len(doc_files) - 10} more files")
            lines.append("")

        lines.append("---")
        lines.append("")
        chapter_num += 1

    # Modules section - include summaries of major modules
    lines.append("# Modules")
    lines.append("")

    # Find all Python packages (directories with __init__.py)
    init_files = list(DOCS_ROOT.rglob("__init___docs.md"))
    print(f"Found {len(init_files)} Python packages")

    for init_file in init_files[:50]:  # Limit to 50 packages
        package_dir = init_file.parent
        package_name = str(package_dir.relative_to(DOCS_ROOT))

        lines.append(f"## Module: {package_name}")
        lines.append("")

        # Include snippet from __init___docs.md
        try:
            with open(init_file, 'r', encoding='utf-8') as f:
                content = f.read()
                # Get overview section
                match = re.search(r'##\s+Overview\s*\n\s*\n(.{0,500})', content, re.DOTALL)
                if match:
                    snippet = match.group(1).strip()
                    lines.append(snippet)
                    lines.append("")
        except Exception:
            pass

        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("# End of Documentation")
    lines.append("")

    return '\n'.join(lines)


def main():
    """Generate all global documentation artifacts."""
    print("Generating global documentation artifacts...")

    # Create keywords.md
    keywords_content = create_global_keywords()
    keywords_file = DOCS_ROOT / "keywords.md"
    with open(keywords_file, 'w', encoding='utf-8') as f:
        f.write(keywords_content)
    print(f"Created: {keywords_file}")

    # Create index.md
    index_content = create_global_index()
    index_file = DOCS_ROOT / "index.md"
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(index_content)
    print(f"Created: {index_file}")

    # Create comprehensive_book.md
    book_content = create_comprehensive_book()
    book_file = DOCS_ROOT / "comprehensive_book.md"
    with open(book_file, 'w', encoding='utf-8') as f:
        f.write(book_content)
    print(f"Created: {book_file}")

    print("\nAll global artifacts created successfully!")


if __name__ == "__main__":
    main()
