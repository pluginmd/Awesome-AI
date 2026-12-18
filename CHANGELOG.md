# Changelog

Dates in this file match `added_date` and `updated_date` values in `data/catalog.json`.
The validator requires a `## YYYY-MM-DD` heading for every catalog date.

## 2026-12-18

### Added

- Initial index scaffold: `data/catalog.json` as the source of truth, `data/catalog.schema.json`, a standard-library generator and validator, per-ecosystem pages under `docs/`, and a GitHub Actions workflow that runs validation on pull requests and pushes.
- Seed catalog of 75 canonical Claude / Anthropic, Grok Build (formerly Cursor), OpenAI, and cross-ecosystem entries. Each GitHub URL comes from the live repository API, and each documentation URL returned HTTP 200 before it was added.
