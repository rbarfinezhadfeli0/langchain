#!/usr/bin/env python3
"""Generate folder-level documentation."""
import os
import json
import re
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set

REPO_ROOT = Path("/home/user/langchain")
DOCS_ROOT = REPO_ROOT / "docs"


def get_all_doc_dirs() -> List[Path]:
    """Get all directories that need folder docs."""
    dirs = []
    for root, dirnames, filenames in os.walk(DOCS_ROOT):
        root_path = Path(root)

        # Skip hidden dirs
        if any(part.startswith('.') for part in root_path.parts):
            continue

        # Skip if no markdown files
        md_files = [f for f in filenames if f.endswith('.md')]
        if not md_files and not dirnames:
            continue

        dirs.append(root_path)

    return sorted(dirs)


def create_folder_index(folder: Path) -> str:
    """Create index.md for a folder."""
    lines = []

    rel_to_docs = folder.relative_to(DOCS_ROOT) if folder != DOCS_ROOT else Path(".")
    lines.append(f"# Index: {rel_to_docs}")
    lines.append("")
    lines.append(f"**Location**: `{rel_to_docs}`")
    lines.append("")

    # List subdirectories
    subdirs = sorted([d for d in folder.iterdir() if d.is_dir() and not d.name.startswith('.')])
    if subdirs:
        lines.append("## Subdirectories")
        lines.append("")
        for subdir in subdirs:
            subdir_name = subdir.name
            # Link to subdirectory's index
            lines.append(f"- [{subdir_name}/](./{subdir_name}/index.md)")
        lines.append("")

    # List documentation files (exclude index, doc, sub, and system files)
    doc_files = sorted([
        f for f in folder.glob("*_docs.md")
        if not f.name.startswith('.')
    ])

    if doc_files:
        lines.append("## Documentation Files")
        lines.append("")
        for doc_file in doc_files:
            base_name = doc_file.stem.replace('_docs', '')
            lines.append(f"- [{base_name}](./{doc_file.name})")
        lines.append("")

    # List keyword files
    kw_files = sorted([
        f for f in folder.glob("*_kw.md")
        if not f.name.startswith('.')
    ])

    if kw_files:
        lines.append("## Keyword Indices")
        lines.append("")
        for kw_file in kw_files:
            base_name = kw_file.stem.replace('_kw', '')
            lines.append(f"- [{base_name} keywords](./{kw_file.name})")
        lines.append("")

    return '\n'.join(lines)


def create_folder_doc(folder: Path) -> str:
    """Create doc.md with narrative context for folder."""
    lines = []

    rel_to_docs = folder.relative_to(DOCS_ROOT) if folder != DOCS_ROOT else Path("root")
    folder_name = str(rel_to_docs).replace('/', ' / ') if rel_to_docs != Path('.') else 'root'

    lines.append(f"# Documentation: {folder_name}")
    lines.append("")

    # Infer purpose from directory name and structure
    dir_name = folder.name if folder != DOCS_ROOT else "root"

    lines.append("## Purpose")
    lines.append("")

    # Smart analysis based on common patterns
    if 'test' in dir_name.lower():
        lines.append("This directory contains test files and testing infrastructure.")
    elif 'doc' in dir_name.lower():
        lines.append("This directory contains documentation files.")
    elif 'lib' in dir_name.lower() or 'src' in dir_name.lower():
        lines.append("This directory contains source code and library modules.")
    elif 'util' in dir_name.lower() or 'helper' in dir_name.lower():
        lines.append("This directory contains utility functions and helper modules.")
    elif 'config' in dir_name.lower():
        lines.append("This directory contains configuration files.")
    elif 'script' in dir_name.lower():
        lines.append("This directory contains executable scripts.")
    elif 'example' in dir_name.lower():
        lines.append("This directory contains example code and demonstrations.")
    else:
        lines.append(f"This directory (`{dir_name}`) is part of the repository structure.")

    lines.append("")

    # Count files
    py_files = list(folder.glob("*.py"))
    md_files = list(folder.glob("*.md"))
    other_files = [f for f in folder.glob("*") if f.is_file() and f.suffix not in ['.py', '.md']]

    lines.append("## Contents")
    lines.append("")
    if py_files:
        lines.append(f"- Python files: {len(py_files)}")
    if md_files:
        lines.append(f"- Documentation files: {len(md_files)}")
    if other_files:
        lines.append(f"- Other files: {len(other_files)}")

    subdirs = [d for d in folder.iterdir() if d.is_dir() and not d.name.startswith('.')]
    if subdirs:
        lines.append(f"- Subdirectories: {len(subdirs)}")

    lines.append("")

    # Key files
    doc_files = sorted([f for f in folder.glob("*_docs.md") if not f.name.startswith('.')])
    if doc_files and len(doc_files) <= 10:
        lines.append("## Key Files")
        lines.append("")
        for doc_file in doc_files:
            base_name = doc_file.stem.replace('_docs', '')
            lines.append(f"- [`{base_name}`](./{doc_file.name})")
        lines.append("")

    # Navigation
    lines.append("## Navigation")
    lines.append("")
    if folder != DOCS_ROOT:
        parent = folder.parent
        lines.append(f"- [Parent Directory](../index.md)")
    lines.append(f"- [Folder Index](./index.md)")
    if subdirs:
        lines.append("- Subdirectories:")
        for subdir in sorted(subdirs)[:5]:  # Limit to 5
            lines.append(f"  - [{subdir.name}/](./{subdir.name}/doc.md)")
    lines.append("")

    return '\n'.join(lines)


def merge_folder_keywords(folder: Path) -> str:
    """Merge keywords from all _kw.md files in folder and subdirectories."""
    lines = []

    rel_to_docs = folder.relative_to(DOCS_ROOT) if folder != DOCS_ROOT else Path("root")

    lines.append(f"# Merged Keywords: {rel_to_docs}")
    lines.append("")
    lines.append("This file contains all keywords extracted from files in this directory and its subdirectories.")
    lines.append("")

    # Collect all keywords
    all_keywords = defaultdict(list)

    # Get all _kw.md files in this folder and subfolders
    kw_files = list(folder.rglob("*_kw.md"))

    lines.append(f"**Total keyword files processed**: {len(kw_files)}")
    lines.append("")

    for kw_file in sorted(kw_files)[:100]:  # Limit to avoid huge files
        rel_kw_path = kw_file.relative_to(folder)
        try:
            with open(kw_file, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract keyword sections (### Keyword)
            keyword_pattern = r'^###\s+(.+?)$'
            keywords = re.findall(keyword_pattern, content, re.MULTILINE)

            for keyword in keywords:
                all_keywords[keyword].append(str(rel_kw_path))

        except Exception as e:
            continue

    # Write merged keywords
    lines.append("## Keywords (A-Z)")
    lines.append("")

    if not all_keywords:
        lines.append("*No keywords extracted*")
    else:
        lines.append(f"Total unique keywords: {len(all_keywords)}")
        lines.append("")

        for keyword in sorted(all_keywords.keys())[:200]:  # Limit to 200 keywords
            sources = all_keywords[keyword]
            lines.append(f"### {keyword}")
            lines.append("")
            lines.append(f"Found in {len(sources)} file(s):")
            for source in sources[:5]:  # Limit sources per keyword
                lines.append(f"- `{source}`")
            if len(sources) > 5:
                lines.append(f"- ... and {len(sources) - 5} more")
            lines.append("")

    return '\n'.join(lines)


def main():
    """Generate folder documentation for all directories."""
    print("Generating folder-level documentation...")

    dirs = get_all_doc_dirs()
    print(f"Found {len(dirs)} directories to process")

    processed = 0
    for folder in dirs:
        try:
            # Create index.md
            index_content = create_folder_index(folder)
            index_file = folder / "index.md"
            with open(index_file, 'w', encoding='utf-8') as f:
                f.write(index_content)

            # Create doc.md
            doc_content = create_folder_doc(folder)
            doc_file = folder / "doc.md"
            with open(doc_file, 'w', encoding='utf-8') as f:
                f.write(doc_content)

            # Create sub.md (merged keywords)
            sub_content = merge_folder_keywords(folder)
            sub_file = folder / "sub.md"
            with open(sub_file, 'w', encoding='utf-8') as f:
                f.write(sub_content)

            processed += 1

            if processed % 10 == 0:
                print(f"Processed {processed}/{len(dirs)} directories")

        except Exception as e:
            print(f"Error processing {folder}: {e}")
            continue

    print(f"\nCompleted: {processed} directories processed")


if __name__ == "__main__":
    main()
