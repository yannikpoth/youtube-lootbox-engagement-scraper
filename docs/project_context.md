# Project Context

## Scientific Goal
The original project quantified differences in audience engagement between videos with vs. without loot boxes.
A secondary analysis path in the legacy code compares pre-lockdown vs. lockdown periods.

## Legacy Pipeline Summary
1. Resolve channel IDs from channel links/handles.
2. Scrape channel/video/comment/reply data with YouTube Data API + `youtube-dl`-based video ID discovery.
3. Store raw entities in SQLite (`channels`, `videos`, `comments`, `comment_replies`).
4. Derive engagement metrics per video (means, frequencies, latency-curve parameters).
5. Export prepared CSVs for PCA and mixed-effects modeling.
6. Run analysis scripts and generate figures.
