# Changelog

Dates in this file match `added_date` and `updated_date` values in `data/catalog.json`.
The validator requires a `## YYYY-MM-DD` heading for every catalog date.

## 2026-12-18

### Added

- Initial index scaffold: `data/catalog.json` as the source of truth, `data/catalog.schema.json`, a standard-library generator and validator, per-ecosystem pages under `docs/`, and a GitHub Actions workflow that runs validation on pull requests and pushes.
- Live catalog of 55 entries from a December 18, 2026 discovery sweep across Claude / Anthropic (17), Grok Build (14), OpenAI (14), and cross-ecosystem projects (10). Each URL returned HTTP 200. Six entries are marked beta.

### Changed

- Replaced the earlier 75-entry starter seed with that live set. Overlapping projects were kept once, under the live entry. Starter entries that were not in the live sweep were removed. `repo_url` is stored only when it points somewhere other than `url`.
