#!/usr/bin/env python3
"""Locate draft cues and private references in PDF or UTF-8 text."""

import argparse
from ipaddress import ip_address
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import urlsplit


CUES = {
    "Draft marker": (
        r"\b(?:TODO|TBD|TBC|TBA|FIXME|placeholder|lorem ipsum|"
        r"to be (?:filled in|added|confirmed|determined|updated))\b|\?\?"
    ),
    "Revision history": (
        r"\b(?:arhieves?|arhieved|archives?|archived|reruns?|recomputed|run ID|"
        r"original (?:error maps|figures|renderings) (?:are |were )?retained|"
        r"original error maps and scaling are retained)\b"
    ),
    "Environment detail": (
        r"\b(?:vGPU(?:[- ]\d+\s?GB)?|(?:hardware|software|runtime) stack|"
        r"stack(?=\s*:)|shared (?:server|host|GPU))\b"
    ),
    "Evidence wording": (
        r"\b(?:(?:author|human|self|manually)[\s\u2010-\u2015-]*report(?:ed|s)?|"
        r"provided by the authors|estimated|preliminary|unverified)\b"
    ),
    "Scope wording": r"\b(?:future work|remain(?:s)? to be (?:measured|tested|evaluated))\b",
}
PATTERNS = {key: re.compile(value, re.IGNORECASE) for key, value in CUES.items()}

PRIVATE_REFERENCE = re.compile(
    r"\b(?:file|ssh|sftp):/|"
    r"(?<![\w./-])(?:~/|/(?:home|root|Users|mnt|scratch|tmp|workspace|autodl-tmp)/)|"
    r"\b[A-Z]:[\\/]\w|\\\\[\w.-]+\\|"
    r"\b(?:ssh|scp|sftp|rsync)\s+(?:-p\s+\d+\s+)?[\w@.-]+",
    re.IGNORECASE,
)
HTTP_URL = re.compile(r"\bhttps?://[^\s<>{}\"']+", re.IGNORECASE)


def private_url(url):
    try:
        parsed = urlsplit(url.rstrip(".,;)"))
        host = (parsed.hostname or "").rstrip(".").lower()
    except ValueError:
        return False
    if parsed.username is not None:
        return True
    if host == "localhost" or host.endswith((".localhost", ".local", ".lan", ".internal")):
        return True
    try:
        return not ip_address(host).is_global
    except ValueError:
        return False


def has_private_reference(text):
    return bool(PRIVATE_REFERENCE.search(text)) or any(
        private_url(match.group()) for match in HTTP_URL.finditer(text)
    )


def findings(text):
    # Poppler may wrap a cue in the middle of a word.
    joined = re.sub(r"(?<=\w)[-\u00ad][ \t]*\n[ \t]*(?=\w)", "", text)
    normalized = " ".join(joined.replace("\u00ad", "").split())
    for label, pattern in PATTERNS.items():
        matches = {match.group().casefold() for match in pattern.finditer(normalized)}
        for cue in sorted(matches):
            yield label, cue
    if has_private_reference(normalized):
        yield "Private reference", "[target omitted]"


def pdf_pages(path):
    text = subprocess.run(
        ["pdftotext", "-raw", "-enc", "UTF-8", str(path.resolve()), "-"],
        check=True,
        capture_output=True,
        encoding="utf-8",
    ).stdout
    pages = text.removesuffix("\f").split("\f")
    for index, page in enumerate(pages, 1):
        yield f"p. {index}", page


def check_pdf_links(path):
    if not shutil.which("pdfinfo"):
        print(f"{path.name} | PDF link annotations require manual inspection")
        return 0
    try:
        output = subprocess.run(
            ["pdfinfo", "-url", str(path.resolve())],
            check=True,
            capture_output=True,
            encoding="utf-8",
        ).stdout
    except (OSError, subprocess.CalledProcessError, UnicodeError):
        print(f"{path.name} | PDF link annotations require manual inspection")
        return 0
    count = 0
    for line in output.splitlines():
        fields = line.split(maxsplit=2)
        if len(fields) == 3 and fields[0].isdigit() and has_private_reference(fields[2]):
            print(f"{path.name} | p. {fields[0]} | Private PDF link | [target omitted]")
            count += 1
    return count


def scan(path):
    is_pdf = path.suffix.casefold() == ".pdf"
    chunks = (
        pdf_pages(path)
        if is_pdf
        else (
            (f"line {number}", line)
            for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1)
        )
    )
    count = 0
    for location, text in chunks:
        if is_pdf and not text.strip():
            print(f"{path.name} | {location} | Visual inspection needed | no extracted text")
        for label, cue in findings(text):
            print(f"{path.name} | {location} | {label} | {cue}")
            count += 1
    if is_pdf:
        count += check_pdf_links(path)
    print(f"{path.name} | {count} cues for review")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="PDF and UTF-8 text files")
    args = parser.parse_args()
    failed = False
    for path in args.files:
        try:
            scan(path)
        except (OSError, subprocess.CalledProcessError, UnicodeError) as error:
            print(f"{path.name} | Could not scan | {type(error).__name__}", file=sys.stderr)
            failed = True
    return 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
