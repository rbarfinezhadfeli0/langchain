#!/usr/bin/env python3
"""Documentation generator for repository files."""
import os
import json
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set, Any, Optional

REPO_ROOT = Path("/home/user/langchain")
DOCS_ROOT = REPO_ROOT / "docs"

class ProgressTracker:
    """Track documentation generation progress."""

    def __init__(self, progress_file: Path):
        self.progress_file = progress_file
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        """Load progress from file."""
        if self.progress_file.exists():
            with open(self.progress_file, 'r') as f:
                return json.load(f)
        return {
            "processed_files": [],
            "failed_files": [],
            "skipped_files": [],
            "last_updated": None,
            "total_docs_created": 0,
            "total_words_estimated": 0
        }

    def save(self):
        """Save progress to file."""
        self.data["last_updated"] = datetime.now().isoformat()
        with open(self.progress_file, 'w') as f:
            json.dump(self.data, f, indent=2)

    def mark_processed(self, file_path: str, docs_created: int, words: int):
        """Mark a file as processed."""
        if file_path not in self.data["processed_files"]:
            self.data["processed_files"].append(file_path)
        self.data["total_docs_created"] += docs_created
        self.data["total_words_estimated"] += words
        self.save()

    def mark_failed(self, file_path: str, error: str):
        """Mark a file as failed."""
        self.data["failed_files"].append({"file": file_path, "error": error})
        self.save()

    def mark_skipped(self, file_path: str, reason: str):
        """Mark a file as skipped."""
        self.data["skipped_files"].append({"file": file_path, "reason": reason})
        self.save()

    def is_processed(self, file_path: str) -> bool:
        """Check if file has been processed."""
        return file_path in self.data["processed_files"]


class KeywordExtractor:
    """Extract keywords from source code."""

    def __init__(self):
        self.python_keywords = {
            'def', 'class', 'import', 'from', 'return', 'if', 'else', 'elif',
            'for', 'while', 'try', 'except', 'with', 'as', 'async', 'await'
        }

    def extract_from_python(self, content: str) -> Dict[str, List[str]]:
        """Extract keywords from Python code."""
        keywords = {}

        # Extract class names
        class_pattern = r'^class\s+(\w+)'
        for match in re.finditer(class_pattern, content, re.MULTILINE):
            class_name = match.group(1)
            keywords[class_name] = ["Class definition"]

        # Extract function/method names
        func_pattern = r'^(?:async\s+)?def\s+(\w+)'
        for match in re.finditer(func_pattern, content, re.MULTILINE):
            func_name = match.group(1)
            if not func_name.startswith('_'):
                keywords[func_name] = ["Function/method"]

        # Extract imports
        import_pattern = r'^(?:from\s+[\w.]+\s+)?import\s+([\w,\s]+)'
        for match in re.finditer(import_pattern, content, re.MULTILINE):
            imports = match.group(1).split(',')
            for imp in imports:
                imp = imp.strip().split(' as ')[0].strip()
                if imp and not imp.startswith('_'):
                    keywords[imp] = ["Imported module/class"]

        # Extract ALL_CAPS constants
        const_pattern = r'^([A-Z_][A-Z0-9_]{2,})\s*='
        for match in re.finditer(const_pattern, content, re.MULTILINE):
            const_name = match.group(1)
            keywords[const_name] = ["Constant"]

        return keywords

    def extract_generic(self, content: str, file_ext: str) -> Dict[str, List[str]]:
        """Extract keywords from generic text."""
        keywords = {}

        # Extract common identifiers (camelCase, snake_case)
        identifier_pattern = r'\b([a-z_][a-z0-9_]{3,}|[A-Z][a-zA-Z0-9]+)\b'
        matches = re.findall(identifier_pattern, content)

        # Count occurrences and filter common words
        from collections import Counter
        common = Counter(matches).most_common(50)

        stop_words = {'the', 'and', 'for', 'with', 'this', 'that', 'from', 'have'}
        for word, count in common:
            if word.lower() not in stop_words and count >= 2:
                keywords[word] = [f"Appears {count} times"]

        return keywords


def read_file_safe(file_path: Path) -> Optional[str]:
    """Safely read a text file."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None


def estimate_word_count(text: str) -> int:
    """Estimate word count in text."""
    return len(text.split())


def sanitize_anchor(text: str) -> str:
    """Create a valid markdown anchor."""
    return re.sub(r'[^a-z0-9-]', '', text.lower().replace(' ', '-'))


def generate_file_docs(file_path: Path, content: str, rel_path: str) -> tuple[str, int]:
    """Generate comprehensive documentation for a file."""
    file_ext = file_path.suffix
    file_name = file_path.name

    # Start building documentation
    doc_lines = []

    # Header
    doc_lines.append(f"# Documentation: {file_name}")
    doc_lines.append("")
    doc_lines.append("## File Metadata")
    doc_lines.append("")
    doc_lines.append(f"- **Path**: `{rel_path}`")
    doc_lines.append(f"- **Type**: {file_ext or 'no extension'}")
    doc_lines.append(f"- **Size**: {len(content)} bytes")
    doc_lines.append(f"- **Lines**: {content.count(chr(10)) + 1}")
    doc_lines.append("")

    # Original source
    doc_lines.append("## Original Source")
    doc_lines.append("")
    doc_lines.append(f"```{file_ext[1:] if file_ext else 'text'}")

    # Truncate very long files for display
    if len(content) > 500000:  # 500KB
        lines = content.split('\n')
        if len(lines) > 1000:
            truncated = '\n'.join(lines[:500])
            doc_lines.append(truncated)
            doc_lines.append("")
            doc_lines.append(f"... [Truncated - showing first 500 of {len(lines)} lines] ...")
        else:
            doc_lines.append(content)
    else:
        doc_lines.append(content)

    doc_lines.append("```")
    doc_lines.append("")

    # High-level overview
    doc_lines.append("## Overview")
    doc_lines.append("")

    if file_ext == '.py':
        doc_lines.append(f"This is a Python source file: `{file_name}`")
        doc_lines.append("")

        # Analyze Python structure
        has_classes = 'class ' in content
        has_functions = 'def ' in content
        has_imports = 'import ' in content
        has_async = 'async ' in content

        if has_classes:
            doc_lines.append("- Contains class definitions")
        if has_functions:
            doc_lines.append("- Contains function definitions")
        if has_imports:
            doc_lines.append("- Imports external modules")
        if has_async:
            doc_lines.append("- Uses asynchronous programming")

        doc_lines.append("")

        # Extract docstrings
        docstring_pattern = r'"""(.*?)"""'
        docstrings = re.findall(docstring_pattern, content, re.DOTALL)
        if docstrings:
            doc_lines.append("### Module Documentation")
            doc_lines.append("")
            if docstrings[0]:
                doc_lines.append(docstrings[0].strip())
                doc_lines.append("")

    elif file_ext in ['.md', '.rst']:
        doc_lines.append(f"This is a documentation file in {file_ext[1:].upper()} format.")
        doc_lines.append("")

    elif file_ext in ['.json', '.yaml', '.yml', '.toml']:
        doc_lines.append(f"This is a configuration file in {file_ext[1:].upper()} format.")
        doc_lines.append("")

    else:
        doc_lines.append(f"File type: {file_ext}")
        doc_lines.append("")

    # Detailed walkthrough for Python files
    if file_ext == '.py':
        doc_lines.append("## Detailed Analysis")
        doc_lines.append("")

        # Extract classes
        class_pattern = r'^class\s+(\w+)(?:\(([^)]*)\))?:'
        classes = list(re.finditer(class_pattern, content, re.MULTILINE))
        if classes:
            doc_lines.append("### Classes")
            doc_lines.append("")
            for match in classes[:20]:  # Limit to first 20
                class_name = match.group(1)
                bases = match.group(2) or ""
                doc_lines.append(f"#### `{class_name}`")
                if bases:
                    doc_lines.append(f"- Inherits from: `{bases}`")
                doc_lines.append("")

        # Extract functions
        func_pattern = r'^(?:async\s+)?def\s+(\w+)\((.*?)\)(?:\s*->\s*(.+?))?:'
        functions = list(re.finditer(func_pattern, content, re.MULTILINE))
        if functions:
            doc_lines.append("### Functions")
            doc_lines.append("")
            for match in functions[:30]:  # Limit to first 30
                func_name = match.group(1)
                params = match.group(2)
                return_type = match.group(3)

                doc_lines.append(f"#### `{func_name}({params})`")
                if return_type:
                    doc_lines.append(f"- Returns: `{return_type.strip()}`")
                doc_lines.append("")

    # Security and performance notes
    doc_lines.append("## Security & Performance Notes")
    doc_lines.append("")

    security_issues = []
    if 'eval(' in content:
        security_issues.append("⚠️ Uses `eval()` - potential security risk")
    if 'exec(' in content:
        security_issues.append("⚠️ Uses `exec()` - potential security risk")
    if 'pickle.' in content:
        security_issues.append("⚠️ Uses pickle - be cautious with untrusted data")
    if '__import__' in content:
        security_issues.append("⚠️ Uses dynamic imports")

    if security_issues:
        for issue in security_issues:
            doc_lines.append(f"- {issue}")
    else:
        doc_lines.append("- No obvious security concerns detected")

    doc_lines.append("")

    # Related files (placeholder)
    doc_lines.append("## Related Files")
    doc_lines.append("")
    doc_lines.append("*To be populated during global analysis phase*")
    doc_lines.append("")

    # Testing notes
    doc_lines.append("## Testing")
    doc_lines.append("")
    if 'test' in file_name.lower():
        doc_lines.append("This file contains tests.")
    else:
        test_path = str(rel_path).replace('/', '_').replace('.py', '')
        doc_lines.append(f"Look for tests in `tests/` directories matching `test_{file_name}` or `{test_path}_test.py`")
    doc_lines.append("")

    doc_content = '\n'.join(doc_lines)
    word_count = estimate_word_count(doc_content)

    return doc_content, word_count


def generate_file_keywords(file_path: Path, content: str, rel_path: str) -> tuple[str, int]:
    """Generate keyword index for a file."""
    extractor = KeywordExtractor()
    file_ext = file_path.suffix

    if file_ext == '.py':
        keywords = extractor.extract_from_python(content)
    else:
        keywords = extractor.extract_generic(content, file_ext)

    kw_lines = []
    kw_lines.append(f"# Keywords: {file_path.name}")
    kw_lines.append("")
    kw_lines.append(f"**Source File**: `{rel_path}`")
    kw_lines.append("")
    kw_lines.append("## Extracted Keywords")
    kw_lines.append("")

    if not keywords:
        kw_lines.append("*No significant keywords extracted*")
    else:
        kw_lines.append(f"Total keywords: {len(keywords)}")
        kw_lines.append("")

        # Sort alphabetically
        for keyword in sorted(keywords.keys())[:100]:  # Limit to 100
            descriptions = keywords[keyword]
            anchor = sanitize_anchor(keyword)
            kw_lines.append(f"### {keyword}")
            kw_lines.append("")
            for desc in descriptions:
                kw_lines.append(f"- {desc}")
            kw_lines.append(f"- Defined in: [{rel_path}](../{file_path.stem}_docs.md)")
            kw_lines.append("")

    kw_content = '\n'.join(kw_lines)
    word_count = estimate_word_count(kw_content)

    return kw_content, word_count


def process_file(file_path: Path, rel_path: str, progress: ProgressTracker) -> bool:
    """Process a single file and generate documentation."""
    if progress.is_processed(rel_path):
        return True

    # Read file
    content = read_file_safe(file_path)
    if content is None:
        progress.mark_failed(rel_path, "Could not read file")
        return False

    # Skip empty files
    if len(content.strip()) == 0:
        progress.mark_skipped(rel_path, "Empty file")
        return True

    # Skip very large files temporarily
    if len(content) > 5_000_000:  # 5MB
        progress.mark_skipped(rel_path, "Very large file - deferred")
        return True

    try:
        # Create output directory
        doc_dir = DOCS_ROOT / file_path.parent.relative_to(REPO_ROOT)
        doc_dir.mkdir(parents=True, exist_ok=True)

        # Generate documentation
        doc_content, doc_words = generate_file_docs(file_path, content, rel_path)
        kw_content, kw_words = generate_file_keywords(file_path, content, rel_path)

        # Save documentation
        doc_file = doc_dir / f"{file_path.stem}_docs.md"
        with open(doc_file, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        # Save keywords
        kw_file = doc_dir / f"{file_path.stem}_kw.md"
        with open(kw_file, 'w', encoding='utf-8') as f:
            f.write(kw_content)

        # Mark as processed
        total_words = doc_words + kw_words
        progress.mark_processed(rel_path, 2, total_words)

        return True

    except Exception as e:
        progress.mark_failed(rel_path, str(e))
        return False


def main(batch_size: int = 100, max_files: Optional[int] = None):
    """Main processing function."""
    # Load inventory
    inventory_path = DOCS_ROOT / "file_inventory.json"
    with open(inventory_path, 'r') as f:
        inventory = json.load(f)

    # Initialize progress tracker
    progress = ProgressTracker(DOCS_ROOT / ".progress.json")

    # Process text files
    text_files = inventory['text_files']
    if max_files:
        text_files = text_files[:max_files]

    print(f"Processing {len(text_files)} text files...")

    processed_count = 0
    failed_count = 0

    for i, rel_path in enumerate(text_files):
        file_path = REPO_ROOT / rel_path

        if not file_path.exists():
            continue

        success = process_file(file_path, rel_path, progress)

        if success:
            processed_count += 1
        else:
            failed_count += 1

        # Progress update
        if (i + 1) % 10 == 0:
            print(f"Processed {i + 1}/{len(text_files)} files "
                  f"({processed_count} successful, {failed_count} failed)")

        # Batch checkpoint
        if (i + 1) % batch_size == 0:
            print(f"Checkpoint: {i + 1} files processed")
            progress.save()

    print(f"\nCompleted: {processed_count} files processed, {failed_count} failed")
    print(f"Total docs created: {progress.data['total_docs_created']}")
    print(f"Estimated words: {progress.data['total_words_estimated']:,}")


if __name__ == "__main__":
    import sys
    max_files = int(sys.argv[1]) if len(sys.argv) > 1 else None
    main(max_files=max_files)
