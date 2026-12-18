"""Unit tests for catalog schema checks and Markdown sync."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import catalog  # noqa: E402


def sample_entry(**overrides: object) -> dict:
    entry = {
        "id": "example-project",
        "name": "Example Project",
        "ecosystem": "claude",
        "category": "library",
        "url": "https://github.com/example/project",
        "description": "A sufficiently long description of an example catalog entry for tests.",
        "tags": ["example", "tests"],
        "added_date": "2026-12-18",
        "updated_date": "2026-12-18",
        "status": "active",
    }
    entry.update(overrides)
    return entry


def sample_catalog(*entries: dict) -> dict:
    return {"version": 1, "entries": list(entries) or [sample_entry()]}


class SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        schema = catalog.load_json(catalog.SCHEMA_PATH)
        if not isinstance(schema, dict):
            raise AssertionError("schema must be an object")
        cls.schema = schema

    def errors_for(self, data: dict) -> list[str]:
        return catalog.schema_errors(data, self.schema)

    def test_sample_entry_passes(self) -> None:
        self.assertEqual(self.errors_for(sample_catalog()), [])

    def test_rejects_unknown_property(self) -> None:
        entry = sample_entry(stars=10)
        errors = self.errors_for(sample_catalog(entry))
        self.assertTrue(any("unexpected property" in error for error in errors), errors)

    def test_rejects_bad_category(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(category="plugin")))
        self.assertTrue(any("category" in error for error in errors), errors)

    def test_rejects_non_https_url(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(url="http://example.com/item")))
        self.assertTrue(any("url" in error for error in errors), errors)

    def test_rejects_bad_date(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(added_date="2026-13-40")))
        self.assertTrue(any("added_date" in error for error in errors), errors)

    def test_rejects_duplicate_tags(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(tags=["api", "api"])))
        self.assertTrue(any("duplicate item" in error for error in errors), errors)


class SemanticTests(unittest.TestCase):
    def test_duplicate_id_and_url(self) -> None:
        first = sample_entry()
        second = sample_entry(id="example-project", url="https://github.com/example/project")
        errors = catalog.semantic_errors(sample_catalog(first, second))
        self.assertTrue(any("duplicate id" in error for error in errors), errors)
        self.assertTrue(any("duplicate URL" in error for error in errors), errors)

    def test_updated_date_before_added_date(self) -> None:
        entry = sample_entry(added_date="2026-12-18", updated_date="2026-12-01")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("earlier than" in error for error in errors), errors)

    def test_repo_url_must_differ_from_url(self) -> None:
        entry = sample_entry(repo_url="https://github.com/example/project")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("repo_url" in error for error in errors), errors)

    def test_changelog_must_cover_entry_dates(self) -> None:
        data = sample_catalog(sample_entry(updated_date="2026-12-19"))
        errors = catalog.changelog_errors(data, "# Changelog\n\n## 2026-12-18\n\n- Seed\n")
        self.assertTrue(any("2026-12-19" in error for error in errors), errors)


class RenderTests(unittest.TestCase):
    def test_render_is_stable_and_groups_entries(self) -> None:
        data = sample_catalog(
            sample_entry(id="zeta", name="Zeta", category="sdk", url="https://example.com/zeta"),
            sample_entry(id="alpha", name="Alpha", category="sdk", url="https://example.com/alpha"),
        )
        first = catalog.render_readme(data)
        second = catalog.render_readme(data)
        self.assertEqual(first, second)
        self.assertLess(first.index("Alpha"), first.index("Zeta"))
        self.assertIn(catalog.GENERATED_BANNER, first)
        self.assertTrue(first.endswith("\n"))

    def test_repository_catalog_passes(self) -> None:
        problems = catalog.validate_repository()
        self.assertEqual(problems, [], "\n".join(problems))

    def test_sync_detects_readme_drift(self) -> None:
        original = catalog.README_PATH.read_text(encoding="utf-8")
        try:
            catalog.README_PATH.write_text(original + "\nextra\n", encoding="utf-8")
            problems = catalog.sync_errors(catalog.load_json(catalog.CATALOG_PATH))
            self.assertTrue(any("README.md" in problem for problem in problems), problems)
        finally:
            catalog.README_PATH.write_text(original, encoding="utf-8")


class CopySafetyTests(unittest.TestCase):
    def test_schema_round_trip_does_not_mutate_sample(self) -> None:
        data = sample_catalog()
        snapshot = copy.deepcopy(data)
        schema = catalog.load_json(catalog.SCHEMA_PATH)
        self.assertIsInstance(schema, dict)
        catalog.schema_errors(data, schema)
        self.assertEqual(data, snapshot)
        json.dumps(data)


if __name__ == "__main__":
    unittest.main()
