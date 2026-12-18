#!/usr/bin/env python3
"""Check the repository: JSON, manifests, skills, the notice, and page links.

Standard library only. Run from anywhere: python3 scripts/validate.py
Exits 0 when clean, 1 with one line per problem otherwise.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The platform name, split so this file passes its own check.
WORD = "apo" + "llo"
NOTICE_MARKERS = ("Unofficial", "Not affiliated with")
SKILL_SECTIONS = ("## Inputs", "## Output", "## Example", "## Stop conditions")
TEXT_SUFFIXES = {".md", ".json", ".html", ".py", ".txt", ".yml", ".yaml", ""}


def repo_files(root):
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if rel.parts[0] == ".git" or "__pycache__" in rel.parts:
            continue
        if path.is_file():
            yield path


def read_notice(root):
    """The README's first line is the notice, as a blockquote."""
    readme = root / "README.md"
    if not readme.is_file():
        return None
    lines = readme.read_text(encoding="utf-8").splitlines()
    first = lines[0] if lines else ""
    if not first.startswith("> "):
        return None
    notice = first[2:].strip()
    if not all(marker in notice for marker in NOTICE_MARKERS):
        return None
    return notice


def check_json(root):
    problems = []
    for path in repo_files(root):
        if path.suffix == ".json":
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except ValueError as err:
                problems.append(f"{path.relative_to(root)}: invalid JSON ({err})")
    return problems


def check_manifests(root):
    problems = []
    manifest = root / ".claude-plugin" / "marketplace.json"
    try:
        market = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [".claude-plugin/marketplace.json: missing or invalid"]
    for key in ("name", "owner", "plugins"):
        if key not in market:
            problems.append(f"marketplace.json: missing {key}")
    for entry in market.get("plugins", []):
        source = entry.get("source", "")
        if not isinstance(source, str) or not source.startswith("./"):
            problems.append(f"marketplace.json: source {source!r} must start with ./")
            continue
        plugin_dir = root / source
        seen = {}
        for kind in (".claude-plugin", ".codex-plugin"):
            meta_path = plugin_dir / kind / "plugin.json"
            try:
                seen[kind] = json.loads(meta_path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                problems.append(f"{source}/{kind}/plugin.json: missing or invalid")
                continue
            if seen[kind].get("name") != entry.get("name"):
                problems.append(f"{source}/{kind}/plugin.json: name differs from marketplace entry")
        if len(seen) == 2 and seen[".claude-plugin"].get("version") != seen[".codex-plugin"].get("version"):
            problems.append(f"{source}: plugin versions differ")
        if not any((plugin_dir / "skills").glob("*/SKILL.md")):
            problems.append(f"{source}: no skills found")
    return problems


def parse_frontmatter(text):
    """Return the frontmatter as a dict of single-line key: value pairs, or None."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        if ":" not in line:
            return None
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return None


def check_skills(root):
    problems = []
    for path in sorted(root.glob("plugins/*/skills/*/SKILL.md")):
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        fields = parse_frontmatter(text)
        if fields is None:
            problems.append(f"{rel}: frontmatter missing or malformed")
            continue
        if fields.get("name") != path.parent.name:
            problems.append(f"{rel}: name must match folder {path.parent.name}")
        description = fields.get("description", "")
        if not description.startswith("Use when "):
            problems.append(f"{rel}: description must start with 'Use when'")
        if not description.endswith(".") or ". " in description or len(description) > 300:
            problems.append(f"{rel}: description must be one sentence under 300 characters")
        for section in SKILL_SECTIONS:
            if not re.search(rf"^{re.escape(section)}\s*$", text, re.M):
                problems.append(f"{rel}: missing section {section}")
        stop = text.split("## Stop conditions")[-1]
        if "credits" not in stop:
            problems.append(f"{rel}: stop conditions must cover credits")
    return problems


def check_word(root):
    """The platform name may appear only inside the notice, never in a path."""
    problems = []
    notice = read_notice(root)
    if notice is None:
        problems.append("README.md: first line must be the unofficial notice as a blockquote")
    for path in repo_files(root):
        rel = path.relative_to(root)
        if WORD in str(rel).lower():
            problems.append(f"{rel}: path contains the platform name")
        if path.suffix not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rest = text.replace(notice, "") if notice else text
        for number, line in enumerate(rest.splitlines(), 1):
            if WORD in line.lower():
                problems.append(f"{rel}:{number}: platform name outside the notice")
    return problems


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs, self.ids, self.refresh = [], set(), []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.hrefs.append(attrs["href"])
        if tag == "meta" and (attrs.get("http-equiv") or "").lower() == "refresh":
            match = re.search(r"url=(.+)$", attrs.get("content") or "", re.I)
            if match:
                self.refresh.append(match.group(1).strip())


def _local_target_ok(base, target):
    target = target.split("#", 1)[0].split("?", 1)[0]
    return not target or (base.parent / target).is_file()


def check_links(root):
    problems = []
    for path in repo_files(root):
        rel = path.relative_to(root)
        if path.suffix == ".html":
            text = path.read_text(encoding="utf-8")
            if "`" in re.sub(r"<(style|script)\b.*?</\1>", "", text, flags=re.S | re.I):
                problems.append(f"{rel}: backtick in page text (use <code>)")
            parser = _Links()
            parser.feed(text)
            for href in parser.hrefs + parser.refresh:
                if re.match(r"^[a-z][a-z0-9+.-]*:", href, re.I):
                    continue
                if href.startswith("#"):
                    if href[1:] not in parser.ids:
                        problems.append(f"{rel}: no element with id {href[1:]}")
                elif not _local_target_ok(path, href):
                    problems.append(f"{rel}: broken link {href}")
        elif path.suffix == ".md":
            text = path.read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)\s]+)\)", text):
                if re.match(r"^[a-z][a-z0-9+.-]*:", href, re.I) or href.startswith("#"):
                    continue
                if not _local_target_ok(path, href):
                    problems.append(f"{rel}: broken link {href}")
    return problems


def check_sample_data(root):
    problems = []
    for path in sorted(root.glob("plugins/*/sample-data/accounts.json")):
        try:
            accounts = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for account in accounts:
            if not str(account.get("domain", "")).endswith(".example"):
                problems.append(f"{path.relative_to(root)}: {account.get('account')} needs a .example domain")
    return problems


CHECKS = (check_json, check_manifests, check_skills, check_word, check_links, check_sample_data)


def validate(root=ROOT):
    problems = []
    for check in CHECKS:
        problems.extend(check(Path(root)))
    return problems


def main():
    problems = validate()
    for problem in problems:
        print(problem)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
