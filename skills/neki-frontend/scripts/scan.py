"""Read-only candidate finder for web source files. No project code is loaded."""
import argparse
import bisect
import os
import re
import sys
from pathlib import Path

TAG = re.compile(r"""<(div|span|a|area|form|link)\b(?:=>|[^<>"'=]|=(?!>)|"[^"]*"|'[^']*')*>""", re.I)
ATTR = re.compile(r"""(?<![\w:-])([\w:-]+)\s*=\s*\{?\s*(?:"([^"]*)"|'([^']*)'|([^\s>}]+))""")
STUB = re.compile(
    r"""(?<![\w:-])on[a-z]\w*\s*=\s*(?:["']\s*["']|\{\s*(?:async\s+)?"""
    r"""(?:(?:\([^)]*\)|\w+)\s*=>|function\s*\([^)]*\))\s*\{\s*\}\s*\})""", re.I)


PATTERNS = {
    "FE-031 hex": r"(?<![\w/-])#(?:[\da-f]{8}|[\da-f]{6}|[\da-f]{3,4})\b",
    "FE-083 outline-none": r"(?<![\w-])outline-none\b|outline\s*:\s*none\b",
    "FE-041 overflow-x-hidden": r"(?<![\w-])overflow-x-hidden\b|overflow-x\s*:\s*hidden\b",
    "FE-006 cliché": (r"\b(?:unleash|elevate|seamless|next-gen|revolutionize|empower|"
                     r"crafted\s+with\s+love|revolusioner|solusi\s+terpadu\s+masa\s+depan)\b"),
}


def candidates(text):
    # Preserve offsets while masking block comments and local fragment links.
    text = re.sub(r"<!--.*?-->|/\*.*?\*/|(?m:^[ \t]*//[^\n]*)",
                  lambda m: " " * len(m[0]), text, flags=re.S)
    text = re.sub(r"""(?i)\bhref\s*=\s*["']#[\da-f]{3,8}["']""",
                  lambda m: m[0].replace("#", "_"), text)
    for rule, pattern in PATTERNS.items():
        for match in re.finditer(pattern, text, re.I):
            yield match.start(), rule
    for match in TAG.finditer(text):
        attrs = {a[1].lower(): (a[2] or a[3] or a[4] or "").strip()
                 for a in ATTR.finditer(match[0])}
        if match[1].lower() in {"div", "span"} and "onclick" in attrs:
            yield match.start(), "FE-085 click-nonnative"
        if attrs.get("href") == "#":
            yield match.start(), "FE-005 hash-link"
        if attrs.get("target", "").lower() == "_blank" and not attrs.get("rel"):
            yield match.start(), "FE-092 blank-rel"
    for match in STUB.finditer(text):
        yield match.start(), "FE-005 stub"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    path = parser.parse_args().path
    if any(p.is_symlink() for p in (path, *path.parents)):
        parser.error("Symbolic links are not scanned.")
    scanned = count = 0
    incomplete = False
    try:
        for file in sources(path):
            try:
                with file.open("rb") as stream:
                    raw = stream.read(2_000_001)
                if len(raw) > 2_000_000 or b"\x00" in raw:
                    raise ValueError
                text = raw.decode("utf-8")
            except (ValueError, OSError):
                print(f"Unreadable, binary, or over 2 MB: {file}", file=sys.stderr)
                incomplete = True
                continue
            scanned += 1
            lines = [m.start() for m in re.finditer("\n", text)]
            for offset, rule in sorted(candidates(text)):
                row = bisect.bisect_left(lines, offset)
                column = offset - (lines[row - 1] if row else -1)
                print(f"{file}:{row + 1}: {rule} (column {column})")
                count += 1
    except OSError as error:
        parser.error(str(error))
    print(f"Files scanned: {scanned} · Candidates: {count}", file=sys.stderr)
    return 2 if incomplete or not scanned else int(bool(count))


EXT = set(".html .htm .css .scss .sass .less .jsx .tsx .js .ts .mjs .vue .svelte "
          ".astro .php .erb .twig .jinja .jinja2 .hbs .cshtml .razor .mdx .ejs".split())
IGNORE = {"node_modules", "vendor", "dist", "build", "coverage", "target", "out", "__pycache__"}


def raise_error(error):
    raise error


def sources(path):
    def allowed(file):
        return (not file.is_symlink() and file.is_file() and file.suffix.lower() in EXT
                and not file.name.startswith(".") and ".min." not in file.name)

    if not path.is_dir():
        if allowed(path):
            yield path
        return
    for root, dirs, files in os.walk(path, onerror=raise_error, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE and not d.startswith(".")
                         and not (Path(root) / d).is_symlink())
        for name in sorted(files):
            file = Path(root) / name
            if allowed(file):
                yield file


if __name__ == "__main__":
    sys.exit(main())
