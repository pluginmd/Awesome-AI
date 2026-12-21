# Contributing

`data/catalog.json` is the source of truth. [`README.md`](README.md) and the stack-map SVGs in [`assets/`](assets/) are generated from it. Edit the catalog, then regenerate the directory. Do not edit `README.md` or the stack-map SVGs by hand.

## Add or update an entry

1. Add or edit an object in the `entries` array of [`data/catalog.json`](data/catalog.json). The shape is [`data/catalog.schema.json`](data/catalog.schema.json).
2. Set `section` to the functional area the project belongs in:
   - `local-models` — Local Models & Inference
   - `mcps` — MCPs & Protocol Tools
   - `coding-agents` — Coding Agents & AI IDEs
   - `harness-engineering` — Harness Engineering
   - `agentic-tooling` — Agentic Tooling & Memory
   - `skills-and-plugins` — Skills & Plugins
   - `sdks-and-apis` — SDKs & APIs
   - `agent-frameworks` — Agent Frameworks & Orchestration
   - `rag-and-knowledge` — RAG, Vector DBs & Knowledge
   - `ontologies-formal-verification` — Ontologies & Formal Verification
   - `evals-and-observability` — Evals & Observability
   - `system-design-and-architecture` — System Design & AI Architecture
   - `training-and-fine-tuning` — Training, Fine-Tuning & Data
   - `training-data-and-pipelines` — Training Data & Dataset Pipelines
   - `multimodal-and-generative` — Multimodal, Voice & Media
   - `apps-and-workflows` — AI Apps, Chat UIs & Workflows
3. Set `ecosystem` to `claude`, `grok-build`, `openai`, `open-source`, or `cross-ecosystem`.
4. Set `category` to `repo`, `skill`, `plugin`, `mcp`, `sdk`, `api`, `feature`, `cli`, `framework`, or `engine`.
5. Point `url` at the project's own repository when a public repo exists. Use `repo_url` only when it is a different link from `url`.
6. Do not add meta `awesome-*` lists. Validation rejects a `url` or `repo_url` whose path has a segment starting with `awesome-` (for example `https://github.com/owner/awesome-mcp-servers`).
7. Keep `added_date` and `updated_date` as `YYYY-MM-DD`. `updated_date` cannot be earlier than `added_date`.
8. Add a `## YYYY-MM-DD` heading to [`CHANGELOG.md`](CHANGELOG.md) for every new `added_date` or `updated_date`.

Entries render in catalog order within each section. Put a project where you want it to appear.

## Regenerate and check

From the repository root:

```bash
python scripts/generate.py
python scripts/validate.py
python -m unittest discover -s tests -v
```

`python scripts/generate.py --check` exits with an error when `README.md` or the stack-map SVGs do not match the catalog. `python scripts/validate.py` checks the JSON Schema, duplicate ids and URLs, date order, changelog coverage, the ban on `awesome-*` list URLs, and that the generated directory and stack maps match the catalog. Both scripts use the Python standard library only.

Pages under `docs/` are not part of the directory. Validation fails if any `docs/*.md` file is present, so removed ecosystem pages cannot drift back in.
