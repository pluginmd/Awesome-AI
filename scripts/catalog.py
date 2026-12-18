"""Load, validate, and render the awesome-ai catalog.

The catalog file is the source of truth. Markdown under README.md and docs/
is generated from it. Validation uses a JSON Schema subset implemented in the
standard library: type, enum, const, required, properties, additionalProperties,
items, min/max length, min/max items, uniqueItems, pattern, format (date, uri),
and local $ref.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "data" / "catalog.json"
SCHEMA_PATH = ROOT / "data" / "catalog.schema.json"
README_PATH = ROOT / "README.md"
CHANGELOG_PATH = ROOT / "CHANGELOG.md"
DOCS_DIR = ROOT / "docs"

GENERATED_BANNER = (
    "<!-- Generated from data/catalog.json by scripts/generate.py. Do not edit by hand. -->"
)

ECOSYSTEMS: list[tuple[str, str, str]] = [
    (
        "claude",
        "Claude / Anthropic",
        "Claude Code, the Claude Agent SDK, Anthropic API clients, Agent Skills, plugins, and notable community indexes.",
    ),
    (
        "grok-build",
        "Grok Build",
        "Grok Build, formerly Cursor: the editor, the grok CLI, skills, plugins, rules, Cloud Agents, and community resources.",
    ),
    (
        "openai",
        "OpenAI",
        "OpenAI API clients, the Agents SDK, Codex, the Responses and Realtime APIs, skills, and notable official projects.",
    ),
    (
        "cross-ecosystem",
        "Cross-ecosystem",
        "Shared standards and bridges used across Claude, Grok Build, and OpenAI, including MCP and Agent Skills.",
    ),
]

CATEGORIES: list[tuple[str, str]] = [
    ("sdk", "SDKs"),
    ("api", "APIs"),
    ("cli", "CLIs"),
    ("framework", "Frameworks"),
    ("library", "Libraries"),
    ("skill", "Skills"),
    ("mcp", "MCP"),
    ("feature", "Features"),
    ("resource", "Resources"),
]

ECOSYSTEM_DOCS = {
    "claude": DOCS_DIR / "claude.md",
    "grok-build": DOCS_DIR / "grok-build.md",
    "openai": DOCS_DIR / "openai.md",
    "cross-ecosystem": DOCS_DIR / "cross-ecosystem.md",
}

ANNOTATIONS = {"$schema", "$id", "title", "description", "$comment"}
SCHEMA_KEYWORDS = ANNOTATIONS | {
    "$ref",
    "$defs",
    "type",
    "enum",
    "const",
    "required",
    "properties",
    "additionalProperties",
    "items",
    "minLength",
    "maxLength",
    "minItems",
    "maxItems",
    "uniqueItems",
    "pattern",
    "format",
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CHANGELOG_HEADING_RE = re.compile(r"^## (\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)


class SchemaError(Exception):
    """The schema document uses a keyword this validator does not implement."""


def load_json(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def _pointer(path: str) -> str:
    return path or "$"


def _resolve_ref(ref: str, root_schema: dict) -> dict:
    if not ref.startswith("#/"):
        raise SchemaError(f"only local $ref pointers are supported, got {ref}")
    node: object = root_schema
    for raw_part in ref[2:].split("/"):
        part = raw_part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or part not in node:
            raise SchemaError(f"unresolvable $ref {ref}")
        node = node[part]
    if not isinstance(node, dict):
        raise SchemaError(f"$ref {ref} did not resolve to an object schema")
    return node


def _type_ok(instance: object, expected: str) -> bool:
    if expected == "object":
        return isinstance(instance, dict)
    if expected == "array":
        return isinstance(instance, list)
    if expected == "string":
        return isinstance(instance, str)
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "boolean":
        return isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    if expected == "null":
        return instance is None
    raise SchemaError(f"unsupported type keyword {expected!r}")


def _format_ok(instance: str, fmt: str) -> bool:
    if fmt == "date":
        if DATE_RE.fullmatch(instance) is None:
            return False
        try:
            date.fromisoformat(instance)
        except ValueError:
            return False
        return True
    if fmt == "uri":
        parsed = urlparse(instance)
        return parsed.scheme == "https" and bool(parsed.netloc)
    raise SchemaError(f"unsupported format keyword {fmt!r}")


def schema_errors(instance: object, schema: dict, root_schema: dict | None = None, path: str = "") -> list[str]:
    """Return human-readable errors. An empty list means the instance is valid."""
    root = schema if root_schema is None else root_schema
    unknown = set(schema) - SCHEMA_KEYWORDS
    if unknown:
        raise SchemaError(
            "schema contains keywords this validator does not implement: "
            + ", ".join(sorted(unknown))
        )
    if "$ref" in schema:
        extras = set(schema) - {"$ref"} - ANNOTATIONS
        if extras:
            raise SchemaError(f"$ref at {path or '$'} is combined with {sorted(extras)}")
        return schema_errors(instance, _resolve_ref(schema["$ref"], root), root, path)

    errors: list[str] = []
    where = _pointer(path)

    if "type" in schema and not _type_ok(instance, schema["type"]):
        errors.append(f"{where}: expected {schema['type']}, got {type(instance).__name__}")
        return errors

    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{where}: {instance!r} is not one of {schema['enum']}")

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{where}: expected {schema['const']!r}, got {instance!r}")

    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{where}: shorter than {schema['minLength']} characters")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{where}: longer than {schema['maxLength']} characters")
        # JSON Schema patterns are not implicitly anchored to the whole string.
        # Patterns in this repo include ^ and $ when they need a full match.
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{where}: does not match {schema['pattern']}")
        if "format" in schema and not _format_ok(instance, schema["format"]):
            errors.append(f"{where}: is not a valid {schema['format']}")

    if isinstance(instance, dict):
        properties: dict = schema.get("properties", {})
        required = schema.get("required", [])
        for key in required:
            if key not in instance:
                errors.append(f"{where}: missing required property {key!r}")
        additional = schema.get("additionalProperties", True)
        for key, value in instance.items():
            child = f"{path}.{key}" if path else key
            if key in properties:
                errors.extend(schema_errors(value, properties[key], root, child))
            elif additional is False:
                errors.append(f"{where}: unexpected property {key!r}")
            elif isinstance(additional, dict):
                errors.extend(schema_errors(value, additional, root, child))

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{where}: fewer than {schema['minItems']} items")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{where}: more than {schema['maxItems']} items")
        if schema.get("uniqueItems"):
            seen: list[str] = []
            for item in instance:
                marker = json.dumps(item, sort_keys=True, ensure_ascii=False)
                if marker in seen:
                    errors.append(f"{where}: duplicate item {item!r}")
                    break
                seen.append(marker)
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                errors.extend(schema_errors(item, item_schema, root, f"{path}[{index}]"))

    return errors


def _parse_date(value: str) -> date | None:
    if DATE_RE.fullmatch(value) is None:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def semantic_errors(data: object) -> list[str]:
    """Catalog rules that sit beside the JSON Schema."""
    if not isinstance(data, dict):
        return ["$: catalog must be a JSON object"]
    entries = data.get("entries")
    if not isinstance(entries, list):
        return ["$.entries: expected an array"]

    errors: list[str] = []
    seen_ids: dict[str, int] = {}
    seen_urls: dict[str, str] = {}

    for index, entry in enumerate(entries):
        where = f"$.entries[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{where}: expected an object")
            continue
        entry_id = entry.get("id")
        if isinstance(entry_id, str):
            if entry_id in seen_ids:
                errors.append(
                    f"{where}.id: duplicate id {entry_id!r} (also at $.entries[{seen_ids[entry_id]}])"
                )
            else:
                seen_ids[entry_id] = index

        url = entry.get("url")
        if isinstance(url, str):
            normalized = url.rstrip("/")
            if normalized in seen_urls:
                errors.append(
                    f"{where}.url: duplicate URL {url} (also used by {seen_urls[normalized]})"
                )
            else:
                seen_urls[normalized] = str(entry_id)
            if any(char.isspace() for char in url) or ")" in url:
                errors.append(f"{where}.url: URL cannot contain whitespace or ')'")

        repo_url = entry.get("repo_url")
        if isinstance(repo_url, str) and isinstance(url, str) and repo_url.rstrip("/") == url.rstrip("/"):
            errors.append(f"{where}.repo_url: omit repo_url when it repeats url")

        name = entry.get("name")
        if isinstance(name, str) and ("[" in name or "]" in name or name != name.strip()):
            errors.append(f"{where}.name: must be trimmed and must not contain brackets")

        description = entry.get("description")
        if isinstance(description, str):
            if description != description.strip() or "\n" in description or "\r" in description:
                errors.append(f"{where}.description: must be a single trimmed line")

        added = entry.get("added_date")
        updated = entry.get("updated_date")
        if isinstance(added, str) and isinstance(updated, str):
            added_date = _parse_date(added)
            updated_date = _parse_date(updated)
            if added_date and updated_date and updated_date < added_date:
                errors.append(f"{where}: updated_date {updated} is earlier than added_date {added}")

    return errors


def changelog_errors(data: object, changelog_text: str) -> list[str]:
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return []
    headings = set(CHANGELOG_HEADING_RE.findall(changelog_text))
    missing: set[str] = set()
    for entry in data["entries"]:
        if not isinstance(entry, dict):
            continue
        for field in ("added_date", "updated_date"):
            value = entry.get(field)
            if isinstance(value, str) and value not in headings:
                missing.add(value)
    if not missing:
        return []
    dates = ", ".join(sorted(missing))
    return [
        "CHANGELOG.md: missing heading(s) for catalog date(s) "
        f"{dates}. Add a section '## YYYY-MM-DD' for each added_date and updated_date."
    ]


def _status_badge(status: str) -> str:
    if status == "active":
        return ""
    return f" [{status}]"


def format_entry(entry: dict) -> str:
    repo = ""
    if entry.get("repo_url"):
        repo = f" ([repo]({entry['repo_url']}))"
    tags = ", ".join(f"`{tag}`" for tag in entry["tags"])
    badge = _status_badge(entry["status"])
    return f"- [{entry['name']}]({entry['url']}){repo}{badge} - {entry['description']} ({tags})"


def _grouped(entries: list[dict]) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        grouped[entry["category"]].append(entry)
    for category_entries in grouped.values():
        category_entries.sort(key=lambda item: (item["name"].casefold(), item["id"]))
    return grouped


def _render_groups(entries: list[dict]) -> list[str]:
    grouped = _grouped(entries)
    lines: list[str] = []
    for category, heading in CATEGORIES:
        section = grouped.get(category)
        if not section:
            continue
        lines.append(f"### {heading}")
        lines.append("")
        lines.extend(format_entry(entry) for entry in section)
        lines.append("")
    return lines


def _count_table(entries: list[dict]) -> list[str]:
    lines = [
        "| Ecosystem | Entries | Active | Beta | Deprecated |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    by_eco: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        by_eco[entry["ecosystem"]].append(entry)
    for key, title, _blurb in ECOSYSTEMS:
        group = by_eco.get(key, [])
        active = sum(1 for entry in group if entry["status"] == "active")
        beta = sum(1 for entry in group if entry["status"] == "beta")
        deprecated = sum(1 for entry in group if entry["status"] == "deprecated")
        lines.append(f"| {title} | {len(group)} | {active} | {beta} | {deprecated} |")
    total_active = sum(1 for entry in entries if entry["status"] == "active")
    total_beta = sum(1 for entry in entries if entry["status"] == "beta")
    total_deprecated = sum(1 for entry in entries if entry["status"] == "deprecated")
    lines.append(
        f"| **Total** | **{len(entries)}** | **{total_active}** | **{total_beta}** | **{total_deprecated}** |"
    )
    return lines


def render_readme(data: dict) -> str:
    entries: list[dict] = data["entries"]
    lines = [
        GENERATED_BANNER,
        "",
        "# awesome-ai",
        "",
        "A curated index of repos, skills, libraries, SDKs, MCP tools, APIs, and features across three AI ecosystems:",
        "",
        "- **Claude / Anthropic:** Claude Code, the Claude Agent SDK, Anthropic SDKs, Skills, plugins, and APIs",
        "- **Grok Build** (formerly Cursor): skills, plugins, rules, Cloud Agents, the CLI, and MCP integrations",
        "- **OpenAI:** SDKs, the Agents SDK, Codex, the Responses and Realtime APIs, and skills",
        "",
        "`data/catalog.json` is the source of truth. This page and the ecosystem pages under `docs/` are generated from it. Upstream projects stay in their own repositories; this index stores links only.",
        "",
        "Community lists are included when they are widely used indexes maintained by independent authors.",
        "",
        "## Catalog",
        "",
        *_count_table(entries),
        "",
        "## Ecosystem pages",
        "",
    ]
    for key, title, _blurb in ECOSYSTEMS:
        filename = ECOSYSTEM_DOCS[key].name
        count = sum(1 for entry in entries if entry["ecosystem"] == key)
        lines.append(f"- [{title}](docs/{filename}) ({count})")
    lines.extend(
        [
            "",
            "## Maintain the index",
            "",
            "1. Add or update an entry in [`data/catalog.json`](data/catalog.json). The shape is defined by [`data/catalog.schema.json`](data/catalog.schema.json).",
            "2. Record the date in [`CHANGELOG.md`](CHANGELOG.md) under a `## YYYY-MM-DD` heading. Every `added_date` and `updated_date` needs a matching heading.",
            "3. Regenerate the Markdown with `python scripts/generate.py`.",
            "4. Check the catalog with `python scripts/validate.py`.",
            "",
            "Validation checks the JSON Schema, duplicate ids and URLs, date order, changelog coverage, and that the generated Markdown matches the catalog.",
            "",
            "Both scripts use the Python standard library only.",
            "",
        ]
    )
    by_eco: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        by_eco[entry["ecosystem"]].append(entry)
    for key, title, blurb in ECOSYSTEMS:
        lines.append(f"## {title}")
        lines.append("")
        lines.append(blurb)
        lines.append("")
        lines.append(f"Full page: [`docs/{ECOSYSTEM_DOCS[key].name}`](docs/{ECOSYSTEM_DOCS[key].name}).")
        lines.append("")
        lines.extend(_render_groups(by_eco.get(key, [])))
    return "\n".join(lines).rstrip() + "\n"


def render_ecosystem(data: dict, ecosystem: str) -> str:
    title = next(label for key, label, _blurb in ECOSYSTEMS if key == ecosystem)
    blurb = next(text for key, _label, text in ECOSYSTEMS if key == ecosystem)
    entries = [entry for entry in data["entries"] if entry["ecosystem"] == ecosystem]
    lines = [
        GENERATED_BANNER,
        "",
        f"# {title}",
        "",
        blurb,
        "",
        f"{len(entries)} entries. [Back to the catalog index](../README.md).",
        "",
        *_render_groups(entries),
    ]
    return "\n".join(lines).rstrip() + "\n"


def generated_documents(data: dict) -> dict[Path, str]:
    documents = {README_PATH: render_readme(data)}
    for ecosystem, path in ECOSYSTEM_DOCS.items():
        documents[path] = render_ecosystem(data, ecosystem)
    return documents


def file_text_errors(path: Path, expected: str) -> list[str]:
    if not path.exists():
        return [f"{path.relative_to(ROOT)}: missing generated file; run python scripts/generate.py"]
    actual = path.read_text(encoding="utf-8")
    if "\r" in actual:
        return [f"{path.relative_to(ROOT)}: carriage return found; generated Markdown uses LF"]
    if actual != expected:
        return [
            f"{path.relative_to(ROOT)}: out of date; run python scripts/generate.py"
        ]
    return []


def sync_errors(data: dict) -> list[str]:
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return []
    errors: list[str] = []
    documents = generated_documents(data)
    expected_docs = {path.name for path in ECOSYSTEM_DOCS.values()}
    if DOCS_DIR.exists():
        for path in sorted(DOCS_DIR.glob("*.md")):
            if path.name not in expected_docs:
                errors.append(f"docs/{path.name}: unexpected Markdown file; generator does not emit it")
    for path, expected in documents.items():
        errors.extend(file_text_errors(path, expected))
    return errors


def validate_repository(root: Path | None = None) -> list[str]:
    """Validate the catalog checked into root. Paths are fixed to this repo layout."""
    del root  # The scripts always operate on the repository that contains them.
    errors: list[str] = []
    try:
        schema = load_json(SCHEMA_PATH)
        data = load_json(CATALOG_PATH)
    except FileNotFoundError as exc:
        return [f"missing file: {exc.filename}"]
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]

    if not isinstance(schema, dict):
        return ["data/catalog.schema.json: schema must be a JSON object"]

    try:
        errors.extend(schema_errors(data, schema))
    except SchemaError as exc:
        return [f"data/catalog.schema.json: {exc}"]

    errors.extend(semantic_errors(data))
    if CHANGELOG_PATH.exists():
        changelog = CHANGELOG_PATH.read_text(encoding="utf-8")
        if "\r" in changelog:
            errors.append("CHANGELOG.md: carriage return found; use LF")
        errors.extend(changelog_errors(data, changelog))
    else:
        errors.append("CHANGELOG.md: missing")
    errors.extend(sync_errors(data))
    return errors


def write_generated(data: dict) -> list[Path]:
    documents = generated_documents(data)
    written: list[Path] = []
    for path, content in documents.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        written.append(path)
    return written
