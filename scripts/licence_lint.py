"""Licence policy of a Coding Factory product: which package licences may ship, read from what.

Pure logic (no IO beyond the dicts handed in), unit-tested in ``tests/unit/test_licence_lint.py``;
``scripts/check_licences.py`` is the thin shell CI runs (the ``licences`` job). The copy of the
module of ``project-template``; it sits in ``scripts/`` because it is a build tool, not server code.

Policy (day-one standard 5 of the vault note ``05 Projects/Coding Factory -- Product Standards``):

    allowed   permissive (MIT, BSD, Apache-2.0, ISC, PSF, Zlib, 0BSD, Unlicense, CC0, CC-BY,
              BlueOak) and weak copyleft used as a library (LGPL, MPL-2.0)
    denied    strong copyleft or non-commercial (GPL, AGPL, SSPL, EUPL, CC-BY-NC, BUSL,
              Commons Clause): such a package cannot ship in a closed product
    unknown   no licence, or one this policy cannot read -> fails too (fail closed) unless
              ``scripts/licence-exceptions.json`` names the package with a reason

An SPDX expression ``A AND B`` needs every term allowed; ``A OR B`` needs one.
Only SHIPPED packages count: the npm lockfile's non-dev packages, and the Python runtime
dependencies of ``pyproject.toml`` with their own requirements (dev tools never ship).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

ALLOWED = "allowed"
DENIED = "denied"
UNKNOWN = "unknown"

# Order matters: the first match wins (AGPL before GPL, LGPL before GPL, BSD before the rest).
_TERMS: tuple[tuple[str, str, str], ...] = (
    (r"\bA-?GPL|AFFERO", DENIED, "AGPL"),
    (r"\bL-?GPL|LESSER GENERAL PUBLIC|LIBRARY GENERAL PUBLIC", ALLOWED, "LGPL"),
    (r"\bGPL|GENERAL PUBLIC LICEN", DENIED, "GPL"),
    (r"\bSSPL|SERVER SIDE PUBLIC", DENIED, "SSPL"),
    (r"\bEUPL", DENIED, "EUPL"),
    (r"\bCC-BY-NC|NON-?COMMERCIAL", DENIED, "CC-BY-NC"),
    (r"\bBUSL|BUSINESS SOURCE", DENIED, "BUSL"),
    (r"COMMONS CLAUSE", DENIED, "Commons-Clause"),
    (r"\b0BSD\b", ALLOWED, "0BSD"),
    (r"\bBSD\b", ALLOWED, "BSD"),
    (r"\bMIT\b|EXPAT", ALLOWED, "MIT"),
    (r"\bAPACHE", ALLOWED, "Apache-2.0"),
    (r"\bISCL?\b", ALLOWED, "ISC"),
    (r"\bPSF|PYTHON SOFTWARE FOUNDATION|\bPYTHON-2\.0", ALLOWED, "PSF-2.0"),
    (r"\bMPL|MOZILLA PUBLIC", ALLOWED, "MPL-2.0"),
    (r"\bZLIB\b", ALLOWED, "Zlib"),
    (r"\bUNLICENSE\b", ALLOWED, "Unlicense"),
    (r"\bCC0\b", ALLOWED, "CC0-1.0"),
    (r"\bCC-BY\b|CREATIVE COMMONS ATTRIBUTION", ALLOWED, "CC-BY"),
    (r"\bBLUEOAK", ALLOWED, "BlueOak-1.0.0"),
    (r"\bHPND\b", ALLOWED, "HPND"),
)


@dataclass(frozen=True)
class Package:
    name: str
    version: str
    licence: str  # as the package states it ("" = none)
    source: str  # "npm" | "python"


@dataclass(frozen=True)
class Finding:
    package: Package
    verdict: str  # ALLOWED | DENIED | UNKNOWN
    why: str


def classify_term(term: str) -> tuple[str, str]:
    """One licence term -> (verdict, short name). An unreadable term is UNKNOWN."""
    t = term.strip().upper()
    if not t or t in {"UNKNOWN", "NONE", "UNLICENSED", "SEE LICENSE IN LICENSE"}:
        return UNKNOWN, term.strip() or "none"
    for pattern, verdict, name in _TERMS:
        if re.search(pattern, t):
            return verdict, name
    return UNKNOWN, term.strip()


def classify(expression: str) -> tuple[str, str]:
    """An SPDX-like expression -> (verdict, why). AND: every term allowed; OR: one is enough."""
    expr = re.sub(r"[()]", " ", expression or "").strip()
    if not expr:
        return UNKNOWN, "no licence stated"
    alternatives = [a for a in re.split(r"\s+OR\s+|\s*/\s*", expr, flags=re.I) if a.strip()]
    results = []
    for alt in alternatives:
        terms = [t for t in re.split(r"\s+AND\s+|\s+WITH\s+.*$", alt, flags=re.I) if t.strip()]
        verdicts = [classify_term(t) for t in terms]
        if any(v == DENIED for v, _ in verdicts):
            results.append((DENIED, " AND ".join(n for _, n in verdicts)))
        elif any(v == UNKNOWN for v, _ in verdicts):
            results.append((UNKNOWN, " AND ".join(n for _, n in verdicts)))
        else:
            results.append((ALLOWED, " AND ".join(n for _, n in verdicts)))
    for wanted in (ALLOWED, UNKNOWN, DENIED):
        for verdict, why in results:
            if verdict == wanted:
                return verdict, why
    return UNKNOWN, expr  # pragma: no cover -- results is never empty


def npm_packages(lock: dict[str, Any]) -> list[Package]:
    """The shipped (non-dev) packages of an npm lockfile v2/v3."""
    out = []
    for path, spec in (lock.get("packages") or {}).items():
        if not path or not isinstance(spec, dict) or spec.get("dev") or spec.get("link"):
            continue
        name = str(spec.get("name") or path.rsplit("node_modules/", 1)[-1])
        lic = spec.get("license", "")
        if isinstance(lic, dict):
            lic = lic.get("type", "")
        out.append(Package(name, str(spec.get("version", "")), str(lic or ""), "npm"))
    return sorted(out, key=lambda p: (p.name, p.version))


_CLASSIFIER = re.compile(r"^License :: (?:OSI Approved :: )?(.+)$")


def python_licence(metadata: dict[str, Any]) -> str:
    """The licence of one Python distribution from its metadata fields: License-Expression,
    else a short License field, else the License classifiers (joined with OR)."""
    expr = str(metadata.get("License-Expression") or "").strip()
    if expr:
        return expr
    field = str(metadata.get("License") or "").strip()
    if field and "\n" not in field and len(field) <= 80 and field.upper() != "UNKNOWN":
        return field
    names = []
    for c in metadata.get("Classifier") or []:
        m = _CLASSIFIER.match(str(c))
        if m and m.group(1) not in {"OSI Approved"}:
            names.append(m.group(1))
    if names:
        return " OR ".join(names)
    return field.splitlines()[0][:80] if field else ""


def requirement_name(req: str) -> tuple[str, list[str], str]:
    """'uvicorn[standard]>=0.34; python_version>"3"' -> ('uvicorn', ['standard'], 'python_version>"3"')."""
    head, _, marker = req.partition(";")
    m = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*(?:\[([^\]]*)\])?", head)
    if not m:
        return "", [], marker.strip()
    extras = [e.strip() for e in (m.group(2) or "").split(",") if e.strip()]
    return m.group(1), extras, marker.strip()


def marker_extra(marker: str) -> str:
    """The extra a requirement marker asks for ('' = none)."""
    m = re.search(r"extra\s*==\s*['\"]([^'\"]+)['\"]", marker)
    return m.group(1) if m else ""


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def review(packages: list[Package], exceptions: dict[str, str] | None = None) -> list[Finding]:
    """One finding per package. A package named in ``exceptions`` (normalized name -> reason) is
    ALLOWED with that reason, whatever its licence."""
    exc = {normalize(k): v for k, v in (exceptions or {}).items()}
    out = []
    for p in packages:
        if normalize(p.name) in exc:
            out.append(Finding(p, ALLOWED, "exception: " + exc[normalize(p.name)]))
            continue
        verdict, why = classify(p.licence)
        out.append(Finding(p, verdict, why))
    return out


def notices_markdown(findings: list[Finding], project: str) -> str:
    """The THIRD_PARTY_NOTICES.md text: every shipped package with its licence."""
    if not findings:
        return f"# Third-party notices\n\n{project} ships no third-party package.\n"
    lines = [
        "# Third-party notices",
        "",
        f"{project} ships the packages below. Generated by `scripts/check_licences.py --notices"
        " THIRD_PARTY_NOTICES.md`; regenerate it when a dependency changes. Each package's full"
        " licence text ships inside the package itself.",
        "",
        "| Package | Version | Source | Licence |",
        "|---------|---------|--------|---------|",
    ]
    for f in sorted(findings, key=lambda f: (f.package.source, f.package.name.lower())):
        name, version = f.package.name.replace("|", "/"), f.package.version.replace("|", "/")
        lic = (f.package.licence or "none").replace("|", "/")
        lines.append(f"| {name} | {version} | {f.package.source} | {lic} |")
    return "\n".join(lines) + "\n"
