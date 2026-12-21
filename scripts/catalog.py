"""Load, validate, and render the awesome-ai catalog.

The catalog file is the source of truth. README.md is generated from it.
Validation uses a JSON Schema subset implemented in the standard library:
type, enum, const, required, properties, additionalProperties, items, min/max
length, min/max items, uniqueItems, pattern, format (date, uri), and local $ref.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "data" / "catalog.json"
SCHEMA_PATH = ROOT / "data" / "catalog.schema.json"
README_PATH = ROOT / "README.md"
CHANGELOG_PATH = ROOT / "CHANGELOG.md"
DOCS_DIR = ROOT / "docs"

# Section id, heading, one-line blurb, and icon. Order here is the directory order.
SECTIONS: list[tuple[str, str, str, str]] = [
    (
        "local-models",
        "Local Models & Inference",
        "Runtimes and engines for running, serving, and fine-tuning models on your own hardware.",
        "🧠",
    ),
    (
        "mcps",
        "MCPs & Protocol Tools",
        "The Model Context Protocol specification, official SDKs, and servers that expose tools to hosts.",
        "🔌",
    ),
    (
        "coding-agents",
        "Coding Agents & AI IDEs",
        "Terminal and editor products for writing, reviewing, and shipping code with a model.",
        "💻",
    ),
    (
        "harness-engineering",
        "Harness Engineering",
        "Sandboxes, agent loops, computer-use runtimes, and durable execution for agents.",
        "🛠️",
    ),
    (
        "agentic-tooling",
        "Agentic Tooling & Memory",
        "Memory, search, browsers, and tools that agents use while they work.",
        "🧰",
    ),
    (
        "skills-and-plugins",
        "Skills & Plugins",
        "Portable skills, plugin marketplaces, and project instruction files.",
        "🧩",
    ),
    (
        "sdks-and-apis",
        "SDKs & APIs",
        "Client libraries, HTTP APIs, and gateways for calling models.",
        "📦",
    ),
    (
        "agent-frameworks",
        "Agent Frameworks & Orchestration",
        "Libraries for tools, handoffs, workflows, and multi-step orchestration.",
        "🕸️",
    ),
    (
        "rag-and-knowledge",
        "RAG, Vector DBs & Knowledge",
        "Vector databases, retrieval pipelines, and document parsing for grounded answers.",
        "📚",
    ),
    (
        "ontologies-formal-verification",
        "Ontologies & Formal Verification",
        "Ontology engines, semantic knowledge graphs, and theorem provers that give AI systems structured, checkable knowledge.",
        "🧮",
    ),
    (
        "evals-and-observability",
        "Evals & Observability",
        "Tracing, evaluation, scoring, and memory for systems running in production.",
        "📈",
    ),
    (
        "system-design-and-architecture",
        "System Design & AI Architecture",
        "Courses, primers, and infrastructure for designing and serving AI systems.",
        "🏗️",
    ),
    (
        "training-and-fine-tuning",
        "Training, Fine-Tuning & Data",
        "Frameworks and recipes for pre-training, fine-tuning, and post-training models.",
        "🎯",
    ),
    (
        "training-data-and-pipelines",
        "Training Data & Dataset Pipelines",
        "Curation, labeling, synthetic data, and pipelines that prepare training sets.",
        "🗂️",
    ),
    (
        "multimodal-and-generative",
        "Multimodal, Voice & Media",
        "Speech, vision, image, video, music, and 3D generation models and tools.",
        "🎨",
    ),
    (
        "apps-and-workflows",
        "AI Apps, Chat UIs & Workflows",
        "Chat interfaces, app builders, and workflow platforms for using models.",
        "💬",
    ),
]

REPO_SLUG = "will-garrett/awesome-ai"
WORKFLOW_FILE = "validate.yml"
BANNER_DARK = ROOT / "assets" / "banner-dark.svg"
BANNER_LIGHT = ROOT / "assets" / "banner-light.svg"

ECOSYSTEM_LABELS: list[tuple[str, str]] = [
    ("open-source", "Open Source"),
    ("cross-ecosystem", "Cross-Ecosystem"),
    ("claude", "Claude"),
    ("openai", "OpenAI"),
    ("grok-build", "Grok Build"),
]

STACK_LAYERS: list[tuple[str, str, list[tuple[str, str]]]] = [
    (
        "models",
        "Models & Data",
        [
            ("localModels", "Local Models"),
            ("training", "Training"),
            ("datasets", "Datasets"),
            ("multimodal", "Multimodal"),
        ],
    ),
    (
        "agents",
        "Agents & Coding",
        [
            ("codingAgents", "Coding Agents"),
            ("harness", "Harness"),
            ("agenticTools", "Agentic Tooling"),
            ("frameworks", "Frameworks"),
        ],
    ),
    (
        "protocols",
        "Protocols & Extensions",
        [
            ("mcps", "MCPs"),
            ("skills", "Skills"),
            ("sdks", "SDKs & APIs"),
        ],
    ),
    (
        "production",
        "Knowledge & Production",
        [
            ("rag", "RAG"),
            ("ontologies-formal-verification", "Ontologies & Verification"),
            ("evals", "Evals"),
            ("systemDesign", "System Design"),
            ("apps", "Apps"),
        ],
    ),
]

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
            if _is_meta_awesome_list(url):
                errors.append(f"{where}.url: meta awesome-* list URLs are not allowed ({url})")

        repo_url = entry.get("repo_url")
        if isinstance(repo_url, str) and isinstance(url, str) and repo_url.rstrip("/") == url.rstrip("/"):
            errors.append(f"{where}.repo_url: omit repo_url when it repeats url")
        if isinstance(repo_url, str) and _is_meta_awesome_list(repo_url):
            errors.append(
                f"{where}.repo_url: meta awesome-* list URLs are not allowed ({repo_url})"
            )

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


def _is_meta_awesome_list(url: str) -> bool:
    """True when a URL path segment names an awesome-* list.

    A segment such as ``awesome-mcp-servers`` is a list-of-lists. A name that
    merely contains the word, such as ``my-awesome-tool``, is left alone.
    """
    path = unquote(urlparse(url).path)
    return any(segment.lower().startswith("awesome-") for segment in path.split("/") if segment)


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
    return f"- **[{entry['name']}]({entry['url']})**{repo}{badge} - {entry['description']} ({tags})"


def _by_section(entries: list[dict]) -> dict[str, list[dict]]:
    """Group entries by section, preserving catalog order within each section."""
    grouped: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        grouped[entry["section"]].append(entry)
    return grouped


def _shields_escape(value: str) -> str:
    return value.replace("-", "--").replace("_", "__").replace(" ", "%20")


def _latest_catalog_date(entries: list[dict]) -> str:
    dates = [
        value
        for entry in entries
        for value in (entry.get("added_date"), entry.get("updated_date"))
        if isinstance(value, str) and DATE_RE.fullmatch(value)
    ]
    return max(dates) if dates else ""


def _progress_bar(count: int, total: int, width: int = 12) -> str:
    if total <= 0 or width <= 0:
        return "░" * max(width, 0)
    filled = round((count / total) * width)
    if count > 0 and filled == 0:
        filled = 1
    filled = min(width, max(0, filled))
    return ("█" * filled) + ("░" * (width - filled))


def _present_sections(grouped: dict[str, list[dict]]) -> list[tuple[str, str, str, str]]:
    known = {key for key, _title, _blurb, _icon in SECTIONS}
    present = [
        (key, title, blurb, icon) for key, title, blurb, icon in SECTIONS if grouped.get(key)
    ]
    # A section value outside the known set still renders, after the known ones,
    # so a catalog edit cannot disappear from the page.
    for key in grouped:
        if key not in known:
            present.append((key, key, "", "•"))
    return present


def _hero_lines(entries: list[dict], section_count: int) -> list[str]:
    latest = _latest_catalog_date(entries)
    workflow_badge = (
        "https://img.shields.io/github/actions/workflow/status/"
        f"{REPO_SLUG}/{WORKFLOW_FILE}?branch=master&style=flat-square"
    )
    workflow_page = f"https://github.com/{REPO_SLUG}/actions/workflows/{WORKFLOW_FILE}"
    entries_badge = (
        "https://img.shields.io/badge/"
        f"{_shields_escape(f'{len(entries)} entries')}-2563EB?style=flat-square"
    )
    sections_badge = (
        "https://img.shields.io/badge/"
        f"{_shields_escape(f'{section_count} sections')}-0F766E?style=flat-square"
    )
    updated_badge = (
        "https://img.shields.io/badge/"
        f"updated-{_shields_escape(latest)}-334155?style=flat-square"
        if latest
        else "https://img.shields.io/badge/updated-unknown-334155?style=flat-square"
    )
    return [
        '<a id="top"></a>',
        "",
        '<div align="center">',
        "",
        "<picture>",
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">',
        '  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">',
        '  <img alt="awesome-ai" src="assets/banner-light.svg" width="100%">',
        "</picture>",
        "",
        "[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)",
        f"[![Entries]({entries_badge})](#explore)",
        f"[![Sections]({sections_badge})](#explore)",
        f"[![Validate]({workflow_badge})]({workflow_page})",
        f"[![Updated]({updated_badge})](#breakdown)",
        "",
        "A curated directory of AI engineering tools, organized by what they are for. Each link goes to the project itself.",
        "",
        "[Explore](#explore) · [Stack map](#architecture) · [Breakdown](#breakdown) · [Contributing](CONTRIBUTING.md)",
        "",
        "</div>",
        "",
    ]


def _explore_lines(present: list[tuple[str, str, str, str]], grouped: dict[str, list[dict]]) -> list[str]:
    lines = [
        '<a id="explore"></a>',
        "",
        "## 🧭 Explore by Category",
        "",
        "| Category | Entries | Focus |",
        "| --- | ---: | --- |",
    ]
    for key, title, blurb, icon in present:
        focus = blurb or title
        lines.append(f"| {icon} [{title}](#{key}) | {len(grouped[key])} | {focus} |")
    lines.extend(["", '<p align="right"><a href="#top">↑ Back to top</a></p>', ""])
    return lines


def _architecture_lines() -> list[str]:
    lines = [
        '<a id="architecture"></a>',
        "",
        "## 🗺️ AI Stack Map",
        "",
        "The directory follows the stack from models and data up through agents, protocols, and production systems.",
        "",
        "```mermaid",
        "flowchart TB",
    ]
    for layer_id, layer_title, nodes in STACK_LAYERS:
        lines.append(f'  subgraph {layer_id}["{layer_title}"]')
        lines.append("    direction LR")
        for node_id, label in nodes:
            lines.append(f'    {node_id}["{label}"]')
        lines.append("  end")
    lines.extend(
        [
            "  models --> agents",
            "  agents --> protocols",
            "  protocols --> production",
            "```",
            "",
            '<p align="right"><a href="#top">↑ Back to top</a></p>',
            "",
        ]
    )
    return lines


def _breakdown_lines(entries: list[dict]) -> list[str]:
    total = len(entries)
    counts = {key: 0 for key, _label in ECOSYSTEM_LABELS}
    for entry in entries:
        ecosystem = entry.get("ecosystem")
        if ecosystem in counts:
            counts[ecosystem] += 1
        elif isinstance(ecosystem, str):
            counts[ecosystem] = counts.get(ecosystem, 0) + 1
    lines = [
        '<a id="breakdown"></a>',
        "",
        "## 📊 Catalog Breakdown",
        "",
        "<details open>",
        "<summary>Entries by ecosystem</summary>",
        "",
        "| Ecosystem | Share | Count |",
        "| --- | --- | ---: |",
    ]
    labels = dict(ECOSYSTEM_LABELS)
    ordered = list(ECOSYSTEM_LABELS) + [
        (key, key) for key in counts if key not in labels
    ]
    for key, label in ordered:
        count = counts.get(key, 0)
        percent = (count / total * 100) if total else 0.0
        lines.append(
            f"| {label} | `{_progress_bar(count, total)}` {percent:.0f}% | {count} |"
        )
    lines.extend(
        [
            "",
            "</details>",
            "",
            '<p align="right"><a href="#top">↑ Back to top</a></p>',
            "",
        ]
    )
    return lines


def render_readme(data: dict) -> str:
    entries: list[dict] = data["entries"]
    grouped = _by_section(entries)
    present = _present_sections(grouped)

    lines = _hero_lines(entries, len(present))
    lines.extend(_explore_lines(present, grouped))
    lines.extend(_architecture_lines())
    lines.extend(_breakdown_lines(entries))
    for key, title, blurb, icon in present:
        count = len(grouped[key])
        noun = "entry" if count == 1 else "entries"
        lines.append(f'<a id="{key}"></a>')
        lines.append("")
        lines.append(f"## {icon} {title}")
        lines.append("")
        if blurb:
            lines.append(f"*{count} {noun} · {blurb}*")
        else:
            lines.append(f"*{count} {noun}*")
        lines.append("")
        lines.extend(format_entry(entry) for entry in grouped[key])
        lines.append("")
        lines.append('<p align="right"><a href="#top">↑ Back to top</a></p>')
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def generated_documents(data: dict) -> dict[Path, str]:
    return {README_PATH: render_readme(data)}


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
    if DOCS_DIR.exists():
        for path in sorted(DOCS_DIR.glob("*.md")):
            errors.append(
                f"docs/{path.name}: unexpected Markdown file; the directory lives in README.md"
            )
    for path, expected in generated_documents(data).items():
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
    for banner in (BANNER_DARK, BANNER_LIGHT):
        if not banner.is_file():
            errors.append(f"{banner.relative_to(ROOT)}: missing banner asset")
    return errors


def write_generated(data: dict) -> list[Path]:
    documents = generated_documents(data)
    written: list[Path] = []
    for path, content in documents.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        written.append(path)
    return written
