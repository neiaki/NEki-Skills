"""Validate the skill and, when present, its repository README without writing."""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

RULE = re.compile(r"^- (FE-\d{3}) \[(P[012])\] \S.*$", re.M)
GATE = re.compile(r"^- (FE-\d{3}) · \S.*$", re.M)
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
SECTIONS = {"references/rules-fe.md": range(1, 141),
            "references/adapter-desktop.md": range(141, 156)}
FILES = ["SKILL.md", *SECTIONS, "references/adapter-web.md",
         "references/anti-slop-banlist.md", "references/qa-audit-template.md",
         "scripts/scan.py", "scripts/check.py", "evals/scenarios.md", "evals/test_cli.py"]


def check(root):
    docs = {}
    for name in FILES:
        file = root / name
        if not file.is_file():
            yield f"File hilang: {name}"
        elif file.suffix == ".md":
            docs[file] = file.read_text(encoding="utf-8")
    entry = docs.get(root / "SKILL.md", "")
    if len(entry.splitlines()) >= 250:
        yield "SKILL.md harus di bawah 250 baris"
    p0 = []
    for file, text in docs.items():
        name = file.relative_to(root).as_posix()
        rules = RULE.findall(text)
        expected = [f"FE-{n:03}" for n in SECTIONS.get(name, ())]
        ids = [key for key, _ in rules]
        if ids != expected:
            yield (f"{name}: periksa urutan, hilang {Counter(expected)-Counter(ids)}, "
                   f"berlebih {Counter(ids)-Counter(expected)}")
        p0.extend(key for key, priority in rules if priority == "P0")
    gates = GATE.findall(entry)
    if len(p0) != 32 or Counter(p0) != Counter(gates):
        yield (f"Indeks P0 tidak sinkron ({len(p0)} aturan, {len(gates)} ringkasan). "
               f"Kurang {Counter(p0)-Counter(gates)}, berlebih {Counter(gates)-Counter(p0)}")
    readme = root.parent.parent / "README.md"
    if root.parent.name == "skills" and readme.is_file() and not readme.is_symlink():
        docs[readme] = readme.read_text(encoding="utf-8")
    for file, text in docs.items():
        for url in LINK.findall(text):
            parts = urlsplit(url)
            if parts.scheme in {"https", "http", "mailto"}:
                continue
            dest = (file.parent / unquote(parts.path)).resolve() if parts.path else file
            if not dest.is_file() or not (dest.is_relative_to(root) or dest == readme):
                yield f"{file.name}: tautan lokal rusak {url}"
            elif parts.fragment:
                headings = re.findall(r"^#{1,6} +(.+)$", dest.read_text(encoding="utf-8"), re.M)
                slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                if unquote(parts.fragment) not in slugs:
                    yield f"{file.name}: anchor hilang {url}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path, nargs="?", default=Path(__file__).resolve().parents[1])
    try:
        errors = list(check(parser.parse_args().skill.resolve()))
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print("OK · 155 ID unik berurutan · 32 P0 sinkron · tautan lokal valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
