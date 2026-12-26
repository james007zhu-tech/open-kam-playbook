#!/usr/bin/env python3
"""
Open KAM Playbook — Sanitization & Leak Scanner

Scans a repository for accidental leakage of:
  - Phone numbers, real email addresses, bank accounts, and 13-digit tax/national IDs
  - Cloud/API credentials and private keys
  - Local machine absolute paths
  - Optional organization-specific private terms (--blocklist <file> or .sanitize-blocklist)

Exits 0 if clean, 1 if any finding is detected.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from typing import Iterable, List, Tuple

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
BINARY_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf",
    ".zip", ".tar", ".gz", ".woff", ".woff2", ".ttf", ".pyc",
}

ALLOWED_EMAIL_DOMAINS = (
    "example.com",
    "example.org",
    "example.net",
    "acme-mfg.example",
    "northstar-ind.example",
)

# Built-in generic leakage patterns: (rule_id, description, compiled_regex)
GENERIC_RULES: List[Tuple[str, str, re.Pattern[str]]] = [
    (
        "SECRET_AWS_KEY",
        "Potential AWS access key ID",
        re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    ),
    (
        "SECRET_GH_TOKEN",
        "Potential GitHub personal access token",
        re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b"),
    ),
    (
        "SECRET_PRIVATE_KEY",
        "Private key block header",
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    ),
    (
        "PII_INTL_PHONE",
        "Potential international phone number",
        re.compile(r"(?<![A-Za-z0-9])\+[1-9]\d{0,2}[\s-]\d{2,4}[\s-]\d{3,4}[\s-]\d{3,4}(?!\d)"),
    ),
    (
        "PII_BANK_ACCOUNT",
        "Potential bank account number pattern (NNN-N-NNNNN-N)",
        re.compile(r"\b\d{3}-\d-\d{5}-\d\b"),
    ),
    (
        "PII_TAX_ID_13",
        "Potential 13-digit tax or national ID",
        re.compile(r"(?<![0-9A-Za-z])\d{13}(?![0-9A-Za-z])"),
    ),
    (
        "LOCAL_ABS_PATH",
        "Absolute local machine user/box path",
        re.compile(r"(?<![A-Za-z0-9_])(?:/home/[A-Za-z0-9._-]+/|/Users/[A-Za-z0-9._-]+/|[A-Z]:\\Users\\[A-Za-z0-9._-]+\\)"),
    ),
]

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")


def iter_files(target: Path) -> Iterable[Path]:
    if target.is_file():
        yield target
        return
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in sorted(files):
            fpath = Path(root) / fname
            if fpath.suffix.lower() in BINARY_EXTS:
                continue
            yield fpath


def load_blocklist(paths: List[Path]) -> List[Tuple[str, re.Pattern[str]]]:
    patterns: List[Tuple[str, re.Pattern[str]]] = []
    for p in paths:
        if not p.exists():
            continue
        for raw_line in p.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("re:"):
                expr = line[3:].strip()
                patterns.append((expr, re.compile(expr, re.IGNORECASE)))
            else:
                patterns.append((line, re.compile(re.escape(line), re.IGNORECASE)))
    return patterns


def scan_file(
    fpath: Path,
    base_dir: Path,
    blocklist: List[Tuple[str, re.Pattern[str]]],
    is_self: bool = False,
) -> List[str]:
    findings: List[str] = []
    try:
        text = fpath.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return findings

    rel = str(fpath.relative_to(base_dir)) if fpath.is_relative_to(base_dir) else str(fpath)

    for lineno, line in enumerate(text.splitlines(), start=1):
        # Skip regex definition lines inside sanitize_check.py itself
        if is_self and ("re.compile(" in line or "PRIVATE KEY" in line):
            continue

        for rule_id, desc, regex in GENERIC_RULES:
            if regex.search(line):
                findings.append(f"{rel}:{lineno}: [{rule_id}] {desc}")

        for match in EMAIL_RE.finditer(line):
            domain = match.group(1).lower()
            if not any(domain == d or domain.endswith("." + d) for d in ALLOWED_EMAIL_DOMAINS):
                findings.append(f"{rel}:{lineno}: [PII_EMAIL] Non-example email domain: {domain}")

        for term, regex in blocklist:
            if regex.search(line):
                findings.append(f"{rel}:{lineno}: [BLOCKLIST] Matched forbidden term ({term})")

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan repository for private data or secret leaks.")
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="File or directory to scan (default: current directory)",
    )
    parser.add_argument(
        "--blocklist",
        action="append",
        default=[],
        help="Path to newline-separated private terms file (prefix line with 're:' for regex)",
    )
    args = parser.parse_args()

    target = Path(args.target).resolve()
    base_dir = target if target.is_dir() else target.parent
    self_path = Path(__file__).resolve()

    blocklist_paths = [Path(p).resolve() for p in args.blocklist]
    default_bl = base_dir / ".sanitize-blocklist"
    if default_bl.exists() and default_bl not in blocklist_paths:
        blocklist_paths.append(default_bl)

    blocklist = load_blocklist(blocklist_paths)

    all_findings: List[str] = []
    scanned = 0
    for fpath in iter_files(target):
        if fpath.name == ".sanitize-blocklist":
            continue
        scanned += 1
        all_findings.extend(scan_file(fpath, base_dir, blocklist, is_self=(fpath.resolve() == self_path)))

    if all_findings:
        print(f"FAIL: {len(all_findings)} leak(s) detected across {scanned} scanned file(s):", file=sys.stderr)
        for item in all_findings:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(f"PASS: 0 leaks detected across {scanned} scanned file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
