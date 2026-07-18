# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

GeoProduct — AI Search Visibility ("GEO") tool: scan a site's AI-visibility, generate structured-data landing pages, monitor citations in AI-generated answers.

## Commands

```bash
source .venv/bin/activate
pytest                               # tests/test_page.py, tests/test_scan.py
geoproduct scan URL -n "Business Name" -q "target query"     # crawl + score AI visibility
geoproduct page -n "Name" --city ... --services ...          # emit landing pages to output/pages
geoproduct monitor -n "Name" -q "query"                      # Perplexity-backed; key gotcha below
geoproduct full -n "Name" -u URL                             # scan + monitor combo
```

macOS default `python3` is 3.9.6 — always use `python3.11` or the `.venv`.

## Architecture

- CLI commands map to modules: `scan` (`scan.py`/`GEOScanner`), `page` (`page.py`/`PageGenerator`), `monitor` (`monitor.py`/`AnswerMonitor`), plus `full` (scan + monitor combo with no module of its own). The `serve` command in cli.py's docstring is planned, not implemented. Shared types live in `models.py`.
- `answer_engine.py` is NOT Perplexity-backed — it is a self-hosted "Open Answer Engine" proxy: open web search (ddgs, or SearXNG via `SEARXNG_URL`) → Crawl4AI fetch → local LLM served by LM Studio (`LMS_API`, default `http://127.0.0.1:1234/v1`; model via `ANSWER_MODEL`). Its Share-of-Answer output is a directional internal signal, not real-engine citation data. It is not part of the CLI; only `run_e0_baseline.py` imports it. The real Perplexity calls live in `monitor.py`.
- The `.venv` has crawl4ai installed **editable from `/Users/impeldown/crawl4ai`** (branch `fix/adaptive-crawler-transparency`) even though pyproject declares a plain PyPI dependency — branch switches in that fork silently change scan behavior, and a naive reinstall would diverge to PyPI.

## Gotchas

- **Missing-key false negatives**: without `PERPLEXITY_API_KEY` (or `--api-key`), `monitor` does NOT fail — a fallback returns `appears=False` for every query, rendering as "✗ NO", indistinguishable from a genuine zero-citation result (the explanatory note survives only in `--json` snippets). `full` silently skips its monitor step when keyless.
- **Gray-zone privacy line**: the three `.sh` scripts launch agent sessions with a hard rule — GRAY-flagged (moral/legal gray-zone) items are deliberated ONLY on the local model (`grayzone-local.sh`, `hermes-local.sh`), never routed through the cloud Hermes/DeepSeek handoff (`handoff-to-hermes.sh`), and never acted on until a decision is recorded in `GRAYZONE_LOCAL_CHANNEL.md`.

The many top-level `*.md` files (E0_*, PHASE1_*, LITERATURE_REVIEW, etc.) are research/strategy artifacts, not code docs; `run_e0_baseline.py` and `build_optimal_presence.py` are experiment scripts tied to them.
