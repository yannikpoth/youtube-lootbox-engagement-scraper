# Migration Plan (KISS, Best-Practice, No Functional Loss)

## Phase 0: Freeze and Baseline
1. Snapshot legacy behavior:
- Record legacy script entrypoints and expected outputs.
- Save one known-good run manifest (inputs, run time, outputs).
2. Protect sensitive data:
- Remove API keys from any tracked files.
- Move cookies/proxies credentials to `.env` and local-only paths.

## Phase 1: Minimal Project Foundation
1. Keep only essential folders: `src/`, `scripts/`, `configs/`, `docs/`, `tests/`.
2. Define a single installation path via `pyproject.toml`.
3. Add `.gitignore` and data policy to prevent large/sensitive commits.

## Phase 2: Scrape Module Migration
1. Move schema creation into `src/yt_lootbox/storage.py`.
2. Move YouTube API calls into `src/yt_lootbox/scrape.py`.
3. Keep data model unchanged initially (functional parity first).
4. Replace bare `except:` with scoped exceptions + clear logs.
5. Add idempotent inserts (`INSERT OR IGNORE`) and run summaries.

## Phase 3: Metrics Module Migration
1. Move metric derivations from `stats.py` into `src/yt_lootbox/metrics.py`.
2. Preserve existing formulas and column names exactly.
3. Add deterministic unit checks:
- `comment_frequency`, `like_frequency`
- `comment_latency`
- `co_latency_y0/asymp/slope/r2`

## Phase 4: Analysis Module Migration
1. Split analysis into reproducible scripts:
- `scripts/run_analysis_loot.py`
- `scripts/run_analysis_lockdown.py`
2. Keep transformation + PCA + LMM logic equivalent.
3. Write output tables/plots to `artifacts/` with timestamped run dirs.

## Phase 5: Validation for Functional Parity
1. Golden-output comparison on a fixed sample dataset.
2. Define tolerance thresholds for numeric equivalence.
3. Document known acceptable deviations (e.g., optimizer nondeterminism).

## Phase 6: GitHub Readiness
1. Finalize README with setup/run examples.
2. Add license, citation file (`CITATION.cff`), and contribution guide.
3. Enable CI for lint + tests + basic smoke run.
4. Tag first public reference release (`v0.1.0`).

## Definition of Done
- A new contributor can install and run each pipeline stage from README instructions.
- No secrets, cookies, databases, or virtualenv files are committed.
- Core metrics and analysis outputs match legacy behavior within defined tolerances.
