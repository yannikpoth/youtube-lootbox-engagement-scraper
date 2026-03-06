# YouTube Lootbox Engagement Scraper

Clean reference implementation for the code pipeline behind the Scientific Reports study:
"A tendency for reduced user engagement in videos that feature loot boxes" (2025).

## Purpose
This repository is a KISS-style rebuild of the original project with three priorities:
1. Preserve the original functional intent.
2. Make the pipeline reproducible and publishable.
3. Remove hidden state, hard-coded secrets, and local-machine coupling.

## Study Context
The paper analyzed user engagement differences between lootbox and non-lootbox gaming videos.
The public abstract reports a dataset of 22,704 videos across 42 channels (January 2020 to September 2022)
retrieved via the YouTube Data API and analyzed with PCA + linear mixed models.

Paper: https://www.nature.com/articles/s41598-025-01482-5

## Current Scope
This repo currently contains:
- A target architecture scaffold (`src/`, `scripts/`, `configs/`, `docs/`).
- Documentation of the legacy codebase and migration steps.
- A CLI skeleton (`yt-lootbox`) for incremental implementation.

## Planned Commands
- `yt-lootbox scrape`
- `yt-lootbox metrics`
- `yt-lootbox analysis-loot`
- `yt-lootbox analysis-lockdown`

## Data Policy
Do not commit raw scraped data, cookies, API keys, or large SQLite databases.
Use anonymized fixtures in `tests/fixtures/` once added.
