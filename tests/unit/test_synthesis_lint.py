"""Unit tests for the blocking L2 synthesis lint (``synthesis/lint.py``, spec.md F2).

Each blocking clause is proven two ways: green on a clean brief, red on a planted breach.
The clean fixture is the same shape the ``azimuth-curator`` evolves; the breach fixtures
mutate exactly one clause so a failure pins the clause that broke.
"""

from __future__ import annotations

from pathlib import Path

from synthesis.lint import (
    check_claim_sourcing,
    check_diff_guard,
    check_editorial_denylist,
    check_evolve_not_duplicate,
    check_frontmatter_schema,
    check_l1_links_exist,
    check_no_repeated_headings,
    check_sources_surfaced,
    find_wikilinks,
    lint_brief,
    load_surfaced_keys,
    split_frontmatter,
)

REPO_ROOT = Path(__file__).resolve().parent.parent.parent

CLEAN_BRIEF = """---
title: Energy Supply Weekly
type: L2-brief
theme: energy-supply
week: 2026-W25
updated: 2026-06-15T06:00:00Z
sources: [natural-gas-storage-eu, crude-oil-inventories]
license: CC-BY-4.0
attribution: azimuth (HemySphere doctrine demonstrator)
---

# Energy Supply Weekly

## Storage

- EU gas storage rose to 62%, up 3 points week-on-week ([[natural-gas-storage-eu]]).

## Inventories

US crude inventories drew down 1.2M barrels this week ([[crude-oil-inventories]]).

## Changelog

- 2026-06-15 — first synthesis cycle from live L1.
"""


def _write_sources(tmp_path: Path, *keys: str) -> Path:
    root = tmp_path / "01 Sources" / "2026-06-15"
    root.mkdir(parents=True)
    for key in keys:
        (root / f"{key}.md").write_text(f"# {key}\n", encoding="utf-8")
    return tmp_path / "01 Sources"


# --- frontmatter split + wikilink extraction -----------------------------------------
def test_split_frontmatter_parses_flat_block() -> None:
    fm, body = split_frontmatter(CLEAN_BRIEF)
    assert fm is not None
    assert fm["type"] == "L2-brief"
    assert fm["license"] == "CC-BY-4.0"
    assert "# Energy Supply Weekly" in body
    assert "title:" not in body  # frontmatter stripped from body


def test_find_wikilinks_strips_alias_and_anchor() -> None:
    assert find_wikilinks("see [[crude-oil-inventories|crude]] and [[x#h]]") == [
        "crude-oil-inventories",
        "x",
    ]


# --- clean brief is green on every clause --------------------------------------------
def test_clean_brief_passes_all(tmp_path: Path) -> None:
    sources = _write_sources(tmp_path, "natural-gas-storage-eu", "crude-oil-inventories")
    assert lint_brief(CLEAN_BRIEF, changed_paths=None, sources_root=sources) == []


# --- 1. claim sourcing ---------------------------------------------------------------
def test_unsourced_claim_paragraph_fails() -> None:
    body = "## Prices\n\nFuel prices climbed sharply this week across the bloc.\n"
    violations = check_claim_sourcing(body)
    assert any("unsourced claim" in v for v in violations)


def test_unsourced_bullet_fails() -> None:
    body = "## Prices\n\n- Diesel jumped 4% with no link to back it.\n"
    assert check_claim_sourcing(body)


def test_wrapped_bullet_link_on_continuation_line_passes() -> None:
    # The [[link]] sits on the bullet's soft-wrapped continuation line, not line 1.
    body = (
        "## Storage\n\n"
        "- EU gas storage rose to 62%, comfortably ahead of the seasonal refill pace\n"
        "  this week ([[natural-gas-storage-eu]]).\n"
    )
    assert check_claim_sourcing(body) == []


def test_one_unsourced_bullet_among_sourced_still_fails() -> None:
    body = (
        "## Prices\n\n"
        "- Diesel held flat ([[fuel-prices]]).\n"
        "- Power jumped with no source to back it.\n"
    )
    violations = check_claim_sourcing(body)
    assert len(violations) == 1
    assert "no source" in violations[0]


def test_changelog_and_tables_are_not_claims() -> None:
    body = (
        "## Data\n\n| field | value |\n| --- | --- |\n| level | 62 |\n\n"
        "## Changelog\n\n- 2026-06-15 — created (no link needed here).\n"
    )
    assert check_claim_sourcing(body) == []


# --- 2. L1 links exist ---------------------------------------------------------------
def test_link_to_missing_l1_note_fails(tmp_path: Path) -> None:
    sources = _write_sources(tmp_path, "natural-gas-storage-eu")  # crude-oil missing
    violations = check_l1_links_exist(CLEAN_BRIEF, sources)
    assert any("crude-oil-inventories" in v for v in violations)


def test_links_check_skipped_without_root() -> None:
    assert check_l1_links_exist(CLEAN_BRIEF, None) == []


# --- 3. frontmatter schema -----------------------------------------------------------
def test_missing_required_key_fails() -> None:
    fm, _ = split_frontmatter(CLEAN_BRIEF.replace("theme: energy-supply\n", ""))
    assert any("theme" in v for v in check_frontmatter_schema(fm))


def test_wrong_license_fails() -> None:
    fm, _ = split_frontmatter(CLEAN_BRIEF.replace("CC-BY-4.0", "MIT"))
    assert any("license" in v for v in check_frontmatter_schema(fm))


def test_bad_week_format_fails() -> None:
    fm, _ = split_frontmatter(CLEAN_BRIEF.replace("week: 2026-W25", "week: 2026-25"))
    assert any("week" in v for v in check_frontmatter_schema(fm))


def test_no_frontmatter_fails() -> None:
    assert check_frontmatter_schema(None)


# --- 4. evolve, not duplicate --------------------------------------------------------
def test_missing_changelog_fails() -> None:
    _, body = split_frontmatter(CLEAN_BRIEF)
    no_changelog = body.split("## Changelog")[0]
    assert check_evolve_not_duplicate(no_changelog)


def test_changelog_without_date_fails() -> None:
    body = "# X\n\nclaim ([[a]]).\n\n## Changelog\n\n- created the brief.\n"
    assert check_evolve_not_duplicate(body)


def test_dated_changelog_passes() -> None:
    _, body = split_frontmatter(CLEAN_BRIEF)
    assert check_evolve_not_duplicate(body) == []


# --- 5. editorial deny-list ----------------------------------------------------------
def test_investment_advice_fails() -> None:
    assert check_editorial_denylist("Traders should buy crude now ([[crude-oil-inventories]]).")


def test_safety_prediction_fails() -> None:
    assert check_editorial_denylist(
        "An imminent disaster looms over the region ([[earthquakes]])."
    )


def test_political_opinion_fails() -> None:
    assert check_editorial_denylist("The corrupt regime is to blame for the shortfall ([[x]]).")


def test_neutral_reporting_passes() -> None:
    assert (
        check_editorial_denylist("EU gas storage rose to 62% ([[natural-gas-storage-eu]]).") == []
    )


def test_opinion_advocacy_fails() -> None:
    # Telling the reader what ought to happen is advocacy, not reporting.
    assert check_editorial_denylist("The world must act to stop this ([[conflict-events]]).")


def test_sensitive_topic_factual_report_passes() -> None:
    # The fact-vs-propaganda line: a factual EVENT record on a sensitive topic is fine —
    # only an opinion/position about it is denied.
    assert (
        check_editorial_denylist(
            "A conflict event was recorded near the border on 2026-06-20 ([[conflict-events]])."
        )
        == []
    )


# --- 6. diff guard -------------------------------------------------------------------
def test_diff_guard_blocks_l1_edit() -> None:
    paths = ["vault/01 Sources/2026-06-15/crude-oil-inventories.md"]
    assert any("L1 source" in v for v in check_diff_guard(paths))


def test_diff_guard_blocks_outside_briefs() -> None:
    assert any("outside" in v for v in check_diff_guard(["ingest/pull.py"]))


def test_diff_guard_allows_briefs_only() -> None:
    assert check_diff_guard(["vault/02 Briefs/Energy Supply Weekly.md"]) == []


def test_diff_guard_skipped_when_none() -> None:
    assert check_diff_guard(None) == []


# --- 7. tool-artifact leak guard (2026-07-15: a curator run committed its tool XML) ---
def test_tool_artifacts_blocked() -> None:
    from synthesis.lint import check_no_tool_artifacts

    leaked = "Observed-only framing held ([[earthquakes]]).\n</content>\n</invoke>"
    violations = check_no_tool_artifacts(leaked)
    assert any("</content>" in v for v in violations)
    assert any("</invoke>" in v for v in violations)


def test_tool_artifacts_clean_on_ordinary_brief() -> None:
    from synthesis.lint import check_no_tool_artifacts

    assert check_no_tool_artifacts(CLEAN_BRIEF) == []


# --- end-to-end planted breaches via lint_brief --------------------------------------
def test_lint_brief_catches_editorial_breach(tmp_path: Path) -> None:
    sources = _write_sources(tmp_path, "natural-gas-storage-eu", "crude-oil-inventories")
    breached = CLEAN_BRIEF.replace(
        "US crude inventories drew down 1.2M barrels this week ([[crude-oil-inventories]]).",
        "Traders should buy crude now, it will rise to $95 ([[crude-oil-inventories]]).",
    )
    violations = lint_brief(breached, changed_paths=None, sources_root=sources)
    assert any("editorial deny-list" in v for v in violations)


def test_lint_brief_catches_l1_mutation_in_commit(tmp_path: Path) -> None:
    sources = _write_sources(tmp_path, "natural-gas-storage-eu", "crude-oil-inventories")
    paths = [
        "vault/02 Briefs/Energy Supply Weekly.md",
        "vault/01 Sources/2026-06-15/crude-oil-inventories.md",
    ]
    violations = lint_brief(CLEAN_BRIEF, changed_paths=paths, sources_root=sources)
    assert any("L1 source" in v for v in violations)


# --- 6. no repeated section heading (2026-11-22: a duplicated brief passed the lint) ---
_STORAGE_SECTION = """## Storage

- EU gas storage rose to 62%, up 3 points week-on-week ([[natural-gas-storage-eu]]).

"""


def _duplicated_brief() -> str:
    """The incident shape: a botched in-place edit pastes a whole sourced section twice."""
    return CLEAN_BRIEF.replace(_STORAGE_SECTION, _STORAGE_SECTION + _STORAGE_SECTION, 1)


def test_repeated_heading_clean_brief_passes() -> None:
    _, body = split_frontmatter(CLEAN_BRIEF)
    assert check_no_repeated_headings(body) == []


def test_repeated_heading_blocked() -> None:
    _, body = split_frontmatter(_duplicated_brief())
    assert check_no_repeated_headings(body) == [
        "repeated section heading (duplicated content?): ## Storage"
    ]


def test_repeated_heading_folds_case_and_spacing() -> None:
    body = "# T\n\n## Reading  the week\n\nx\n\n## reading the WEEK ##\n\ny\n"
    assert len(check_no_repeated_headings(body)) == 1


def test_same_subheading_under_different_sections_is_fine() -> None:
    # Benchmark.md shape: each compared product carries its own ### Scorecard / ### Verdict.
    body = (
        "# Benchmark\n\n## Forecast product\n\n### Scorecard\n\na\n\n### Verdict\n\nb\n\n"
        "## Intelligence product\n\n### Scorecard\n\nc\n\n### Verdict\n\nd\n"
    )
    assert check_no_repeated_headings(body) == []


def test_same_subheading_twice_in_one_section_blocked() -> None:
    body = "# B\n\n## Forecast product\n\n### Verdict\n\na\n\n### Verdict\n\nb\n"
    assert check_no_repeated_headings(body) == [
        "repeated section heading (duplicated content?): ### Verdict"
    ]


def test_same_text_at_different_levels_is_fine() -> None:
    body = "# Prices\n\n## Prices\n\nx\n"
    assert check_no_repeated_headings(body) == []


def test_heading_inside_code_fence_is_not_a_heading() -> None:
    body = "# B\n\n## Storage\n\n```\n## Storage\n```\n\n~~~\n## Storage\n~~~\n"
    assert check_no_repeated_headings(body) == []


def test_tilde_inside_backtick_fence_does_not_close_it() -> None:
    body = "# B\n\n## Storage\n\n```\n~~~\n## Storage\n```\n"
    assert check_no_repeated_headings(body) == []


def test_hash_in_heading_text_is_kept() -> None:
    # "## C#" and "## C" are different headings; only " #" after a space is a closer.
    assert check_no_repeated_headings("# B\n\n## C#\n\nx\n\n## C\n\ny\n") == []
    assert len(check_no_repeated_headings("# B\n\n## C ##\n\nx\n\n## C\n\ny\n")) == 1


def test_lint_brief_catches_duplicated_brief(tmp_path: Path) -> None:
    sources = _write_sources(tmp_path, "natural-gas-storage-eu", "crude-oil-inventories")
    violations = lint_brief(_duplicated_brief(), changed_paths=None, sources_root=sources)
    # Every other clause passes the duplicate (each copy is sourced): only this one fails.
    assert violations == ["repeated section heading (duplicated content?): ## Storage"]


def test_cli_fails_a_duplicated_brief_outside_the_repo(tmp_path: Path) -> None:
    import subprocess
    import sys

    brief = tmp_path / "Energy Supply Weekly.md"
    brief.write_text(_duplicated_brief(), encoding="utf-8")
    sources = _write_sources(tmp_path, "natural-gas-storage-eu", "crude-oil-inventories")
    run = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "check_synthesis.py"),
            "--brief",
            str(brief),
            "--sources-root",
            str(sources),
        ],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
    )
    assert run.returncode == 1, run.stdout + run.stderr
    assert "repeated section heading" in run.stdout
    assert str(brief) in run.stdout


# --- sources: names only surfaced registry keys (W50) ----------------------------------------
# The Macro & Markets brief kept the retired world-bank-indicators channel (surfaced:false since
# 2026-08-14) in its ``sources:`` list, so the daily curator read "no world-bank-indicators note
# all week" as a pipeline gap and kept filing it. A brief may only list a source that ingests.
SURFACED = frozenset({"natural-gas-storage-eu", "crude-oil-inventories"})


def test_sources_surfaced_clean() -> None:
    fm, _ = split_frontmatter(CLEAN_BRIEF)
    assert check_sources_surfaced(fm, SURFACED) == []


def test_sources_surfaced_flags_a_retired_source() -> None:
    fm, _ = split_frontmatter(
        CLEAN_BRIEF.replace(
            "crude-oil-inventories]", "crude-oil-inventories, world-bank-indicators]"
        )
    )
    violations = check_sources_surfaced(fm, SURFACED)
    assert len(violations) == 1 and "world-bank-indicators" in violations[0]


def test_sources_surfaced_skipped_without_registry() -> None:
    fm, _ = split_frontmatter(CLEAN_BRIEF.replace("crude-oil-inventories]", "ghost]"))
    assert check_sources_surfaced(fm, None) == []


def test_lint_brief_wires_sources_surfaced() -> None:
    text = CLEAN_BRIEF.replace("crude-oil-inventories]", "crude-oil-inventories, ghost]")
    assert any("ghost" in v for v in lint_brief(text, surfaced_keys=SURFACED))


def test_load_surfaced_keys_reads_the_registry() -> None:
    keys = load_surfaced_keys(REPO_ROOT / "sources" / "registry.json")
    assert "world-bank-gdp" in keys
    assert "world-bank-indicators" not in keys  # retired channel, surfaced:false


def test_load_surfaced_keys_fails_closed(tmp_path: Path) -> None:
    import pytest

    bad = tmp_path / "registry.json"
    bad.write_text("{not json", encoding="utf-8")
    with pytest.raises(ValueError, match="registry"):
        load_surfaced_keys(bad)
    with pytest.raises(ValueError, match="registry"):
        load_surfaced_keys(tmp_path / "missing.json")


def test_live_briefs_list_only_surfaced_sources() -> None:
    keys = load_surfaced_keys(REPO_ROOT / "sources" / "registry.json")
    for brief in sorted((REPO_ROOT / "vault" / "02 Briefs").glob("*.md")):
        fm, _ = split_frontmatter(brief.read_text(encoding="utf-8"))
        if fm is None or not fm.get("sources", "").strip():
            continue
        assert check_sources_surfaced(fm, keys) == [], brief.name
