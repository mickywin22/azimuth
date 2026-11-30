#!/usr/bin/env python3
"""Deploy the built azimuth site to Vercel as a static upload that Vercel does not rebuild.

The site is built here (``build_site.py`` + ``build_rdf.py``, the same two commands the
Cloudflare workflow runs) and uploaded as-is: Vercel serves the exact bytes the build made
and runs no build of its own. Before anything is uploaded the build is checked offline,
fail-closed: the landing page, the stylesheet, every brief page and every menu page must be
there, and every same-site link on the landing page, the menu pages and the brief pages must
lead to a file of the build. A build that fails the check is never uploaded.

``vercel/vercel.json`` is copied into the upload root: no framework, no build, and the same
four security headers as ``cloudflare/_headers``.

Credentials come from the environment only, never from the command line: ``VERCEL_TOKEN``,
``VERCEL_ORG_ID`` (the team) and ``VERCEL_PROJECT_ID`` (the ``azimuth`` project). The Vercel
CLI reads all three itself, so the token never appears in a process list.

Usage::

    python scripts/deploy_vercel.py --site _site --dry-run   # check + stage, upload nothing
    python scripts/deploy_vercel.py --site _site             # check, stage, deploy to production
    python scripts/deploy_vercel.py --site _site --json      # the result as one JSON object
    python scripts/deploy_vercel.py --site _site --dry-run --live-url https://azimuth.emi-factory.dev
                                         # open every page and link of the build on the live site

``--live-url`` (after a deploy, or alone with ``--dry-run``) opens every menu page, brief page,
the stylesheet and every same-site link those pages carry on the live address; anything but
200 fails the run.

Exit 0 deployed (or dry run passed) · 1 the build or the live sweep failed · 2 the deploy
could not run.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable

REPO_ROOT = Path(__file__).resolve().parents[1]
VERCEL_CONFIG = REPO_ROOT / "vercel" / "vercel.json"

# The pages a visitor reaches from the site menu (the nav of every brief and menu page).
MENU_PAGES = (
    "index.html",
    "answers.html",
    "autonomy.html",
    "benchmark.html",
    "editorial.html",
    "graph.html",
    "linked-data.html",
)
STYLESHEET = "assets/style.css"
CREDENTIALS = ("VERCEL_TOKEN", "VERCEL_ORG_ID", "VERCEL_PROJECT_ID")

_LINK = re.compile(r"""(?:href|src)\s*=\s*["']([^"'#?]+)""", re.IGNORECASE)
_EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)
# Script bodies build links at run time (a.href = "sources/" + ...): not links of the page.
_SCRIPT = re.compile(r"<script\b[^>]*>.*?</script>", re.IGNORECASE | re.DOTALL)


def brief_pages(site: Path) -> list[str]:
    """Every brief page of the build, as site-relative paths."""
    briefs = site / "briefs"
    if not briefs.is_dir():
        return []
    return sorted(f"briefs/{p.name}" for p in briefs.glob("*.html"))


def local_links(page: Path, site: Path) -> list[str]:
    """The same-site links of one page, resolved to site-relative paths."""
    text = _SCRIPT.sub("", page.read_text(encoding="utf-8", errors="replace"))
    out: list[str] = []
    for href in _LINK.findall(text):
        href = urllib.parse.unquote(href.strip())
        if not href or _EXTERNAL.match(href):
            continue
        target = (site / href.lstrip("/")) if href.startswith("/") else (page.parent / href)
        try:
            rel = target.resolve().relative_to(site.resolve())
        except ValueError:
            out.append(href)  # a link that leaves the site root is reported as itself
            continue
        out.append(rel.as_posix())
    return out


def check_site(site: Path) -> tuple[list[str], list[str]]:
    """Check a built site offline. Returns (pages checked, problems); no problem = deployable."""
    pages, problems, _ = _walk(site)
    return pages, problems


def site_urls(site: Path) -> list[str]:
    """Every path a visitor must be able to open: the menu and brief pages, the stylesheet and
    every same-site link those pages carry (site-relative, sorted, each once)."""
    pages, _, targets = _walk(site)
    return sorted({*pages, STYLESHEET, *targets})


def _walk(site: Path) -> tuple[list[str], list[str], set[str]]:
    problems: list[str] = []
    if not site.is_dir():
        return [], [f"the site directory {site} is not there"], set()
    briefs = brief_pages(site)
    if not briefs:
        problems.append("the build has no brief page under briefs/")
    pages = [*MENU_PAGES, *briefs]
    for rel in [*pages, STYLESHEET]:
        if not (site / rel).is_file():
            problems.append(f"{rel} is missing from the build")
    seen: set[str] = set()
    for rel in pages:
        page = site / rel
        if not page.is_file():
            continue
        for target in local_links(page, site):
            if target in seen:
                continue
            seen.add(target)
            if not (_exact_file(site, target) or _exact_file(site, f"{target}/index.html")):
                problems.append(f"{rel} links to {target}, which is not in the build")
    return pages, problems, seen


def _exact_file(site: Path, rel: str) -> bool:
    """Is ``rel`` a file of the build, letter case and all? A case-insensitive disk (macOS)
    would open ``Briefs/x.html`` for ``briefs/x.html``; the live host would answer 404."""
    here = site
    for part in rel.split("/"):
        if part in ("", ".", "..") or not here.is_dir() or part not in os.listdir(here):
            return False
        here = here / part
    return here.is_file()


def http_status(url: str, tries: int = 2) -> int:
    """The status a GET of one URL answers; 0 = no answer at all, after one retry (a network
    blip is retried, an HTTP status never is)."""
    req = urllib.request.Request(url, headers={"User-Agent": "azimuth-deploy-check"})
    for _ in range(max(1, tries)):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:  # https base only
                return int(resp.status)
        except urllib.error.HTTPError as e:
            return int(e.code)
        except (urllib.error.URLError, OSError):
            continue
    return 0


def live_sweep(
    site: Path, base: str, fetch: Callable[[str], int] = http_status
) -> tuple[int, list[str]]:
    """Open every path of ``site_urls`` on the live ``base``. Returns (paths checked, failures)."""
    if not base.startswith("https://"):
        return 0, [f"the live address {base} is not https"]
    base = base.rstrip("/") + "/"
    urls = site_urls(site)
    if not urls:
        return 0, ["the build names no path to check"]
    with ThreadPoolExecutor(max_workers=16) as pool:
        codes = list(pool.map(lambda rel: fetch(base + urllib.parse.quote(rel)), urls))
    fails = [
        f"/{rel} answered {code}" if code else f"/{rel} gave no answer (network)"
        for rel, code in zip(urls, codes, strict=True)
        if code != 200
    ]
    return len(urls), fails


def stage(site: Path, dest: Path) -> Path:
    """Copy the build and the Vercel config into a fresh upload root."""
    if not VERCEL_CONFIG.is_file():
        raise FileNotFoundError(f"missing {VERCEL_CONFIG}")
    root = dest / "upload"
    shutil.copytree(site, root)
    shutil.copyfile(VERCEL_CONFIG, root / "vercel.json")
    return root


def missing_credentials(env: dict[str, str]) -> list[str]:
    return [name for name in CREDENTIALS if not env.get(name, "").strip()]


def deploy_argv(upload_root: Path) -> list[str]:
    """The Vercel CLI call. Credentials ride the environment, never these arguments."""
    return ["vercel", "deploy", str(upload_root), "--prod", "--yes"]


_URL = re.compile(r"https://[a-z0-9.-]+\.vercel\.app")
_ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")


def deployment_url(stdout: str, stderr: str = "") -> str:
    """The deployment URL the CLI prints: stdout when piped, else its "Production:" line."""
    for line in _ANSI.sub("", stdout).splitlines():
        m = _URL.match(line.strip())
        if m:
            return m.group(0)
    for line in _ANSI.sub("", stderr).splitlines():
        if "Production:" in line:
            m = _URL.search(line)
            if m:
                return m.group(0)
    return ""


def read_deployment(url: str, env: dict[str, str]) -> dict[str, str]:
    """The deployment's id and state, read back from the Vercel API."""
    host = urllib.parse.quote(url.removeprefix("https://").rstrip("/"), safe="")
    team = urllib.parse.urlencode({"teamId": env["VERCEL_ORG_ID"]})
    api = f"https://api.vercel.com/v13/deployments/{host}?{team}"
    req = urllib.request.Request(api, headers={"Authorization": f"Bearer {env['VERCEL_TOKEN']}"})
    with urllib.request.urlopen(req, timeout=30) as resp:  # fixed https host
        data = json.load(resp)
    return {"id": str(data.get("id", "")), "state": str(data.get("readyState", "")), "url": url}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Deploy the built azimuth site to Vercel.")
    ap.add_argument("--site", default="_site", help="the built site (default: _site)")
    ap.add_argument("--dry-run", action="store_true", help="check and stage only, upload nothing")
    ap.add_argument("--json", action="store_true", help="print the result as one JSON object")
    ap.add_argument(
        "--live-url",
        default="",
        help="after the deploy (or alone with --dry-run), open every page + link on this https address",
    )
    ap.add_argument("--timeout", type=int, default=1800, help="seconds the upload may take")
    args = ap.parse_args(argv)

    site = Path(args.site)
    result: dict[str, object] = {"site": str(site), "dry_run": args.dry_run}

    def done(code: int) -> int:
        result["exit"] = code
        if args.json:
            print(json.dumps(result))
        else:
            for k, v in result.items():
                print(f"{k}: {v}")
        return code

    def sweep(code: int) -> int:
        if not args.live_url:
            return code
        checked, fails = live_sweep(site, args.live_url)
        result["live_url"] = args.live_url
        result["live_paths_checked"] = checked
        result["live_failures"] = fails
        return 1 if fails else code

    pages, problems = check_site(site)
    result["pages_checked"] = len(pages)
    result["problems"] = problems
    if problems:
        return done(1)

    env = dict(os.environ)
    if not args.dry_run:
        missing = missing_credentials(env)
        if missing:
            result["error"] = "not set: " + ", ".join(missing)
            return done(2)

    with tempfile.TemporaryDirectory(prefix="azimuth-vercel-") as tmp:
        try:
            root = stage(site, Path(tmp))
        except OSError as e:
            result["error"] = f"the upload could not be staged: {e}"
            return done(2)
        result["staged_files"] = sum(1 for p in root.rglob("*") if p.is_file())
        if args.dry_run:
            return done(sweep(0))
        try:
            proc = subprocess.run(  # fixed argv, no shell
                deploy_argv(root), env=env, capture_output=True, text=True, timeout=args.timeout
            )
        except (OSError, subprocess.TimeoutExpired) as e:
            result["error"] = f"the Vercel CLI did not finish: {type(e).__name__}"
            return done(2)
        url = deployment_url(proc.stdout, proc.stderr)
        if proc.returncode != 0 or not url:
            tail = (proc.stderr or proc.stdout).strip().splitlines()[-3:]
            result["error"] = f"vercel deploy exited {proc.returncode}: " + " | ".join(tail)
            return done(2)
    try:
        result["deployment"] = read_deployment(url, env)
    except Exception as e:  # any API failure means the deploy is not proven
        result["deployment"] = {"url": url}
        result["error"] = f"the deployment could not be read back: {type(e).__name__}"
        return done(2)
    if result["deployment"]["state"] != "READY":  # type: ignore[index]
        result["error"] = "the deployment is not READY"
        return done(2)
    return done(sweep(0))


if __name__ == "__main__":
    sys.exit(main())
