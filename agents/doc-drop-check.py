#!/usr/bin/env python3
"""Drop check: list sentences of old docs that no longer appear in the new docs.

Use when moving, splitting or merging Markdown docs: copy the folder first,
restructure, then run
    doc-drop-check.py <backup folder> <new folder> [--top-only] [--skip SUBFOLDER]
It prints every sentence of the old .md files that is not found anywhere in
the new .md files, then the count. Comparison is words only: case, markup,
line wrapping and table padding don't matter. --top-only reads only the top
level of the old folder; --skip leaves a subfolder of the new folder out
(old files kept unchanged, as in docs/pre-standard). Always exits 0. Each flag is put back or explained.
Rule: ~/agents/projects.md ("When you change a project").
"""
import argparse
import os
import re
import sys

MARKER = re.compile(r"^\s*(#+|-|\d+\.|\|)\s*(\[[ xX]\]\s*)?")
BLOCK_START = re.compile(r"^\s*(#|-|\d+\.|\|)")
SENTENCE_END = re.compile(r"(?<=[.;!?])\s+(?=[A-Z(`*])")
MIN_LEN = 12  # shorter normalized fragments ("done", headings) are skipped


def norm(text):
    """Lowercase words and digits only, single-spaced, leading marker removed."""
    text = MARKER.sub("", text, count=1)
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def paragraphs(path):
    """Join wrapped lines; a blank line, heading, list item or table row starts a
    new one. Lines that are only an HTML comment (`<!-- home-only -->`) are dropped."""
    buf = []
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        for line in f:
            line = line.strip()
            comment = line.startswith("<!--") and line.endswith("-->")
            if not line or comment or BLOCK_START.match(line):
                if buf:
                    yield " ".join(buf)
                buf = []
            if line and not comment:
                buf.append(line)
    if buf:
        yield " ".join(buf)


def md_files(root, top_only=False, skip=()):
    skip = {os.path.normpath(os.path.join(root, s)) for s in skip}
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if os.path.normpath(os.path.join(folder, d)) not in skip)
        for name in sorted(files):
            if name.endswith(".md"):
                yield os.path.join(folder, name)
        if top_only:
            break


def check(old, new, top_only=False, skip=()):
    """[(path relative to old, sentence)] for each old sentence missing from new.
    skip: subfolders of new to leave out, such as the old files kept in docs/pre-standard."""
    new_text = " " + " ".join(norm(p) for f in md_files(new, skip=skip) for p in paragraphs(f)) + " "
    missing = []
    for path in md_files(old, top_only):
        rel = os.path.relpath(path, old)
        for para in paragraphs(path):
            for sentence in SENTENCE_END.split(para):
                n = norm(sentence)
                if len(n) >= MIN_LEN and f" {n} " not in new_text:
                    missing.append((rel, sentence.strip()))
    return missing


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("old", help="the backup taken before the change")
    ap.add_argument("new", help="the folder after the change")
    ap.add_argument("--top-only", action="store_true", help="read only the top level of OLD")
    ap.add_argument("--skip", action="append", default=[], metavar="SUBFOLDER",
                    help="leave out this subfolder of NEW (repeatable), e.g. docs/pre-standard")
    args = ap.parse_args(argv)
    for folder in (args.old, args.new):
        if not os.path.isdir(folder):
            ap.error(f"not a folder: {folder}")
    if next(md_files(args.old, args.top_only), None) is None:
        ap.error(f"no .md files in {args.old}: wrong backup folder?")
    missing = check(args.old, args.new, args.top_only, args.skip)
    for rel, sentence in missing:
        print(f"MISSING [{rel}] {sentence}")
    print(f"{len(missing)} sentence(s) not found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
