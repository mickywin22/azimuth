#!/usr/bin/env python3
"""Licence check of the shipped packages -- the ``licences`` CI job (day-one standard 5).

Reads the licence of every package the product ships and fails when one is denied (strong
copyleft, non-commercial) or unknown, naming each. The policy is the pure module
``scripts/licence_lint.py``; this file is the IO shell. Stdlib only.

Sources:
  --npm-lock PATH   an npm lockfile (v2/v3): its non-dev packages (no install needed)
  --python          the Python runtime dependencies of pyproject.toml, with their own
                    requirements, read from the installed environment (run after
                    ``pip install -e .``); a declared dependency that is not installed fails
Default (no source given): both, with src/frontend/package-lock.json.

  --exceptions PATH   vetted packages {"name": "reason"} (default scripts/licence-exceptions.json)
  --notices PATH      also write the notices file (THIRD_PARTY_NOTICES.md)
  --json              machine-readable result

Exit 0 = every shipped package is allowed · 1 = a package is denied or unknown · 2 = the check
could not run (unreadable lockfile or pyproject, a dependency not installed).
"""

from __future__ import annotations

import argparse
import importlib.metadata as md
import json
import sys
import tomllib
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS = str(_REPO_ROOT / "scripts")
if _SCRIPTS not in sys.path:
    sys.path.insert(0, _SCRIPTS)

from licence_lint import (  # noqa: E402
    ALLOWED,
    Package,
    marker_extra,
    normalize,
    notices_markdown,
    npm_packages,
    python_licence,
    requirement_name,
    review,
)


class CheckError(Exception):
    """The check cannot run (exit 2)."""


def read_npm(lock_path: Path) -> list[Package]:
    try:
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CheckError(f"cannot read the lockfile {lock_path}: {exc}") from exc
    return npm_packages(lock)


def _meta_dict(dist: md.Distribution) -> dict[str, object]:
    meta = dist.metadata
    return {
        "License-Expression": meta.get("License-Expression") or "",
        "License": meta.get("License") or "",
        "Classifier": meta.get_all("Classifier") or [],
    }


def read_python(pyproject: Path) -> list[Package]:
    """The runtime dependency closure of pyproject.toml, from the installed environment."""
    try:
        project = tomllib.loads(pyproject.read_text(encoding="utf-8")).get("project", {})
    except (OSError, ValueError) as exc:
        raise CheckError(f"cannot read {pyproject}: {exc}") from exc
    queue: list[tuple[str, list[str]]] = []
    for req in project.get("dependencies", []):
        name, extras, _ = requirement_name(str(req))
        if name:
            queue.append((name, extras))
    seen: dict[str, Package] = {}
    roots = {normalize(n) for n, _ in queue}
    while queue:
        name, extras = queue.pop()
        key = normalize(name)
        try:
            dist = md.distribution(name)
        except md.PackageNotFoundError as exc:
            if key in roots:
                raise CheckError(f"{name} is not installed: run pip install -e . first") from exc
            continue  # a requirement behind a marker this platform does not meet
        if key not in seen:
            seen[key] = Package(
                dist.metadata["Name"] or name,
                dist.version,
                python_licence(_meta_dict(dist)),
                "python",
            )
        for req in dist.requires or []:
            sub, sub_extras, marker = requirement_name(req)
            want = marker_extra(marker)
            if not sub or (want and want not in extras):
                continue
            if normalize(sub) not in seen:
                queue.append((sub, sub_extras))
    return sorted(seen.values(), key=lambda p: p.name.lower())


def read_exceptions(path: Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CheckError(f"cannot read {path}: {exc}") from exc
    return {str(k): str(v) for k, v in (data.get("packages") or {}).items()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--npm-lock", default="")
    ap.add_argument("--python", action="store_true")
    ap.add_argument("--root", default=str(_REPO_ROOT))
    ap.add_argument("--exceptions", default="")
    ap.add_argument("--notices", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    root = Path(args.root)
    use_npm, use_py = bool(args.npm_lock), args.python
    if not use_npm and not use_py:
        use_npm, use_py = True, True
    lock = (
        Path(args.npm_lock) if args.npm_lock else root / "src" / "frontend" / "package-lock.json"
    )
    try:
        packages: list[Package] = []
        if use_npm:
            packages += read_npm(lock)
        if use_py:
            packages += read_python(root / "pyproject.toml")
        exc_path = (
            Path(args.exceptions)
            if args.exceptions
            else root / "scripts" / "licence-exceptions.json"
        )
        findings = review(packages, read_exceptions(exc_path))
    except CheckError as exc:
        print(f"licence check could not run: {exc}", file=sys.stderr)
        return 2
    bad = [f for f in findings if f.verdict != ALLOWED]
    if args.notices:
        project = "This product"
        try:
            name = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"][
                "name"
            ]
            project = str(name)
        except (OSError, ValueError, KeyError):
            pass
        Path(args.notices).write_text(notices_markdown(findings, project), encoding="utf-8")
    if args.json:
        print(
            json.dumps(
                {
                    "packages": len(findings),
                    "bad": [
                        {
                            "name": f.package.name,
                            "version": f.package.version,
                            "source": f.package.source,
                            "licence": f.package.licence,
                            "verdict": f.verdict,
                            "why": f.why,
                        }
                        for f in bad
                    ],
                }
            )
        )
    else:
        for f in bad:
            print(
                f"{f.verdict.upper():8} {f.package.source}:{f.package.name}@{f.package.version} -- {f.why}"
            )
        print(f"licence check: {len(findings)} shipped package(s), {len(bad)} not allowed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
