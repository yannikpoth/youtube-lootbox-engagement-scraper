# Current Codebase Analysis (Legacy)

## What Works
- End-to-end scrape orchestration exists (`scraper/main.py`).
- SQLite schema captures channels/videos/comments/replies (`scraper/database.py`).
- Derived metrics are computed (`scraper/stats.py`), including latency curve fit (`co_latency_*`).
- Separate scripts run PCA + mixed models for lootbox and lockdown analyses.

## Key Risks / Cleanup Targets
1. Secrets and credentials handling
- API keys are managed inline in code comments.
- Cookie file usage is local-file dependent.

2. Reproducibility
- No clean install path from a fresh machine.
- Multiple env snapshots and oversized dependency lists.

3. Reliability
- Broad bare `except:` blocks hide failures.
- Network/proxy behavior is tightly coupled and not observable.

4. Structure
- Scrape logic, transformation logic, and run orchestration are mixed.
- No tests, no stable CLI contract, no typed configs.

5. Publishability
- Repository contains large artifacts and virtualenv folders.
- Sensitive/runtime-generated files are colocated with source.

## Environment Constraint Observed During Audit
Several top-level legacy files are marked `dataless` (iCloud placeholders), which blocks direct local reads in restricted environments.
