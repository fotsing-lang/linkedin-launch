#!/usr/bin/env python3
"""Conformance gate for the LinkedIn Launch skills repository.

Checks the Agent Skills spec (https://agentskills.io/specification) plus this
repository's own rules, and verifies the generated catalogue is not stale.

Usage:
  python3 scripts/validate_skills.py            # static checks + catalogue drift
  python3 scripts/validate_skills.py --links    # also HEAD-check external links
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib import request, error
from urllib.parse import urlparse

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install -r requirements.txt")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_catalog as gc  # noqa: E402

ROOT = gc.ROOT
errors: list[str] = []
warns: list[str] = []


def err(m: str) -> None:
    errors.append(m)


def warn(m: str) -> None:
    warns.append(m)


NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REL_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BUNDLED = re.compile(r"(?<![\w./])(references|scripts|assets)/([A-Za-z0-9._-]+)")


def check_skills() -> None:
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        d, name = p.parent, p.parent.name
        text = p.read_text()
        try:
            fm, body = gc.fm_and_body(text)
        except Exception as e:  # noqa: BLE001
            err(f"{name}: frontmatter does not parse ({e})")
            continue

        n = fm.get("name")
        if not n:
            err(f"{name}: missing 'name'")
        elif n != name:
            err(f"{name}: name '{n}' does not match directory '{name}'")
        elif not NAME_RE.match(str(n)) or len(str(n)) > 64:
            err(f"{name}: invalid name (lowercase kebab-case, <=64 chars)")

        desc = fm.get("description")
        if not desc:
            err(f"{name}: missing 'description'")
        elif len(str(desc)) > 1024:
            err(f"{name}: description is {len(str(desc))} chars (> 1024)")

        if not fm.get("license"):
            err(f"{name}: missing top-level 'license'")

        md = fm.get("metadata") or {}
        if not isinstance(md, dict):
            err(f"{name}: 'metadata' must be a map of string keys to string values")
        else:
            ver = md.get("version", "")
            if not str(ver).strip():
                err(f"{name}: missing metadata.version")
            elif not isinstance(ver, str):
                err(f"{name}: metadata.version must be a quoted string (YAML parses 1.0 as a number)")

        comp = fm.get("compatibility")
        if comp is not None and len(str(comp)) > 500:
            err(f"{name}: compatibility is {len(str(comp))} chars (> 500)")

        body_lines = body.rstrip("\n").count("\n") + 1
        if body_lines > 500:
            err(f"{name}: SKILL.md body is {body_lines} lines (> 500)")
        elif body_lines > 400:
            warn(f"{name}: SKILL.md body is {body_lines} lines (approaching the 500 ceiling)")

        for kind, fname in set(BUNDLED.findall(text)):
            if not (d / kind / fname).exists():
                err(f"{name}: references missing bundled file {kind}/{fname}")

        refdir = d / "references"
        if refdir.is_dir():
            for sub in refdir.iterdir():
                if sub.is_dir():
                    err(f"{name}: references/ must be flat (found subdirectory {sub.name})")
            for rf in refdir.glob("*.md"):
                for target in REL_LINK.findall(rf.read_text()):
                    if target.startswith("#") or "://" in target:
                        continue
                    if (rf.parent / target).exists():
                        err(f"{name}: chained reference {rf.name} -> {target} (keep one level of indirection)")

        ev = d / "evals" / "evals.json"
        if ev.is_file():
            try:
                data = json.loads(ev.read_text())
            except Exception as e:  # noqa: BLE001
                err(f"{name}: evals/evals.json is not valid JSON ({e})")
                continue
            if data.get("skill_name") != name:
                err(f"{name}: evals.json skill_name '{data.get('skill_name')}' != '{name}'")
            cases = data.get("evals")
            if not isinstance(cases, list) or not cases:
                err(f"{name}: evals.json needs a non-empty 'evals' array")
            else:
                for c in cases:
                    for key in ("id", "prompt", "expected_output", "assertions"):
                        if key not in c:
                            err(f"{name}: eval case missing '{key}'")
                    a = c.get("assertions")
                    if not isinstance(a, list) or not a or not all(isinstance(x, str) and x.strip() for x in a):
                        err(f"{name}: eval {c.get('id')} assertions must be a non-empty list of strings")


def check_catalog() -> None:
    for path, content in gc.render().items():
        current = path.read_text() if path.exists() else ""
        if current != content:
            err(f"generated file is stale: {path.relative_to(ROOT)} (run scripts/generate_catalog.py)")


def check_links(fetch: bool) -> None:
    url_cache: dict[str, bool | None] = {}
    for p in sorted(ROOT.rglob("*.md")):
        if ".git" in p.parts:
            continue
        for target in REL_LINK.findall(p.read_text()):
            if target.startswith("#") or target.startswith("mailto:"):
                continue
            if target.startswith(("http://", "https://")):
                if "<" in target or ">" in target:
                    warn(f"placeholder URL (skipped): {target} in {p.relative_to(ROOT)}")
                    continue
                if urlparse(target).netloc == "":
                    err(f"malformed URL: {target} in {p.relative_to(ROOT)}")
                elif fetch:
                    if target not in url_cache:
                        url_cache[target] = link_ok(target)
                    if not url_cache[target]:
                        err(f"unreachable link: {target} in {p.relative_to(ROOT)}")
                continue
            rel = target.split("#", 1)[0]
            if rel and not (p.parent / rel).exists():
                err(f"broken relative link: {target} in {p.relative_to(ROOT)}")


def link_ok(url: str) -> bool:
    req = request.Request(url, method="HEAD", headers={"User-Agent": "linkedin-launch-link-check"})
    try:
        with request.urlopen(req, timeout=15) as r:  # noqa: S310
            return r.status < 400
    except error.HTTPError as e:
        return e.code < 400
    except Exception:  # noqa: BLE001
        return False


def check_manifests() -> None:
    for f in (ROOT / ".claude-plugin").glob("*.json"):
        try:
            json.loads(f.read_text())
        except Exception as e:  # noqa: BLE001
            err(f"{f.relative_to(ROOT)}: invalid JSON ({e})")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--links", action="store_true", help="also HTTP-check external links")
    args = ap.parse_args()

    check_skills()
    check_catalog()
    check_manifests()
    check_links(args.links)

    for w in warns:
        print(f"WARN  {w}")
    for e in errors:
        print(f"FAIL  {e}")
    n_skills = len(list((ROOT / "skills").glob("*/SKILL.md")))
    if errors:
        print(f"\n{n_skills} skills checked — {len(errors)} error(s), {len(warns)} warning(s)")
        return 1
    print(f"\n{n_skills} skills checked — OK, {len(warns)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
