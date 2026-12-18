<!-- Generated from data/catalog.json by scripts/generate.py. Do not edit by hand. -->

# awesome-ai

A curated index of repos, skills, libraries, SDKs, MCP tools, APIs, and features across three AI ecosystems:

- **Claude / Anthropic:** Claude Code, the Claude Agent SDK, Anthropic SDKs, Skills, plugins, and APIs
- **Grok Build** (formerly Cursor): skills, plugins, rules, Cloud Agents, the CLI, and MCP integrations
- **OpenAI:** SDKs, the Agents SDK, Codex, the Responses and Realtime APIs, and skills

`data/catalog.json` is the source of truth. This page and the ecosystem pages under `docs/` are generated from it. Upstream projects stay in their own repositories; this index stores links only.

Community lists are included when they are widely used indexes maintained by independent authors.

## Catalog

| Ecosystem | Entries | Active | Beta | Deprecated |
| --- | ---: | ---: | ---: | ---: |
| Claude / Anthropic | 17 | 14 | 3 | 0 |
| Grok Build | 14 | 12 | 2 | 0 |
| OpenAI | 14 | 13 | 1 | 0 |
| Cross-ecosystem | 10 | 10 | 0 | 0 |
| **Total** | **55** | **49** | **6** | **0** |

## Ecosystem pages

- [Claude / Anthropic](docs/claude.md) (17)
- [Grok Build](docs/grok-build.md) (14)
- [OpenAI](docs/openai.md) (14)
- [Cross-ecosystem](docs/cross-ecosystem.md) (10)

## Maintain the index

1. Add or update an entry in [`data/catalog.json`](data/catalog.json). The shape is defined by [`data/catalog.schema.json`](data/catalog.schema.json).
2. Record the date in [`CHANGELOG.md`](CHANGELOG.md) under a `## YYYY-MM-DD` heading. Every `added_date` and `updated_date` needs a matching heading.
3. Regenerate the Markdown with `python scripts/generate.py`.
4. Check the catalog with `python scripts/validate.py`.

Validation checks the JSON Schema, duplicate ids and URLs, date order, changelog coverage, and that the generated Markdown matches the catalog.

Both scripts use the Python standard library only.

## Claude / Anthropic

Claude Code, the Claude Agent SDK, Anthropic API clients, Agent Skills, plugins, and notable community indexes.

Full page: [`docs/claude.md`](docs/claude.md).

### SDKs

- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python) - Official Python client library for the Claude API (pip install anthropic). (`anthropic`, `sdk`, `python`, `api`)
- [Anthropic Rust SDK](https://github.com/anthropics/anthropic-sdk-rust) [beta] - Official Rust client for the Claude API (cargo add anthropic), launched in public beta on December 16, 2026 with streaming, structured outputs, and OpenTelemetry tracing. (`anthropic`, `sdk`, `rust`, `beta`)
- [Anthropic TypeScript SDK](https://github.com/anthropics/anthropic-sdk-typescript) - Official TypeScript/JavaScript client library for the Claude API (@anthropic-ai/sdk). (`anthropic`, `sdk`, `typescript`, `api`)
- [Claude Agent SDK (Python)](https://github.com/anthropics/claude-agent-sdk-python) - Python SDK for building agents on the Claude Code agent loop, with custom tools, hooks, MCP, and sessions. (`anthropic`, `agent-sdk`, `python`)
- [Claude Agent SDK (TypeScript)](https://github.com/anthropics/claude-agent-sdk-typescript) - TypeScript SDK (@anthropic-ai/claude-agent-sdk) for building agents with the Claude Code harness. (`anthropic`, `agent-sdk`, `typescript`)

### APIs

- [Claude API version 2026-10-21](https://claude.com/changelog/api-version-2026-10-21) - New dated Claude API version shipped with new major SDK versions across languages. (`anthropic`, `api`, `versioning`, `changelog`)
- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) [beta] - Anthropic-hosted agent harness (beta) with managed sandboxes, sessions, built-in tools, and MCP support for running long-running agents via the API. (`anthropic`, `managed-agents`, `agents`, `beta`)
- [Claude Message Threads](https://platform.claude.com/docs/en/build-with-claude/message-threads) [beta] - Public-beta API feature that keeps conversation state server-side so each request sends only new messages. (`anthropic`, `api`, `threads`, `beta`)

### CLIs

- [Claude Code](https://github.com/anthropics/claude-code) - Anthropic's agentic coding tool for the terminal, IDE, and web, with skills, plugins, hooks, MCP, and subagents. (`anthropic`, `claude-code`, `coding-agent`, `cli`)

### Libraries

- [Claude Code GitHub Action](https://github.com/anthropics/claude-code-action) - GitHub Action that runs Claude Code in CI to respond to @claude mentions, review PRs, and implement changes. (`anthropic`, `claude-code`, `github-actions`, `ci`)

### Skills

- [Anthropic Agent Skills](https://github.com/anthropics/skills) - Anthropic's public repository of Agent Skills, including document skills (docx, pdf, pptx, xlsx), each a folder with a SKILL.md plus instructions and resources. (`anthropic`, `skills`, `claude-code`, `agent-skills`)

### MCP

- [Claude MCP Connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) - Lets the Claude Messages API call tools on remote MCP servers directly, without building an MCP client. (`anthropic`, `mcp`, `api`, `remote-mcp`)

### Features

- [Claude Async Tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools) - Messages API support for long-running custom tools, letting Claude keep working while slow tool calls finish and return results later. (`anthropic`, `tool-use`, `async`, `agents`)
- [Claude Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) - Server-side summarization of older conversation turns, on demand or at a token threshold, so long agent conversations stay within the context window. (`anthropic`, `context`, `compaction`, `api`)
- [Claude Fast Mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode) - Generally available speed tier for Claude Opus 5.5 that delivers up to 2.5x higher output tokens per second at premium pricing. (`anthropic`, `performance`, `fast-mode`, `opus`)

### Resources

- [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code) - Community-maintained curated list of Claude Code skills, hooks, plugins, orchestrators, and tooling. (`anthropic`, `claude-code`, `awesome-list`, `community`)
- [Claude Code Official Plugins Marketplace](https://github.com/anthropics/claude-plugins-official) - Anthropic-maintained curated marketplace of Claude Code plugins, installed with /plugin install <name>@claude-plugins-official. (`anthropic`, `claude-code`, `plugins`, `marketplace`)

## Grok Build

Grok Build, formerly Cursor: the editor, the grok CLI, skills, plugins, rules, Cloud Agents, and community resources.

Full page: [`docs/grok-build.md`](docs/grok-build.md).

### SDKs

- [Grok Build TypeScript SDK](https://docs.grok.com/build/agents-window/sdk/typescript) - TypeScript SDK for creating and managing local and cloud Grok Build agents programmatically (Agent.create). (`grok-build`, `sdk`, `typescript`, `cloud-agents`)

### APIs

- [Grok Build Cloud Agents API](https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints) [beta] - REST API (public beta) to create cloud agents, enqueue runs, and manage automations. (`grok-build`, `api`, `cloud-agents`, `beta`)

### CLIs

- [Grok Build (open-source harness and TUI)](https://github.com/xai-org/grok-build) - SpaceXAI's open-source Rust coding agent harness and terminal UI for Grok Build, with interactive, headless, and ACP editor modes. (`grok-build`, `cli`, `tui`, `rust`, `open-source`)

### Skills

- [Awesome Cursor Skills](https://github.com/spencerpauly/awesome-cursor-skills) - Curated community list of skills and marketplace plugins for Cursor / Grok Build. (`grok-build`, `cursor`, `skills`, `community`)
- [Skills, Plugins & Marketplaces (Grok Build docs)](https://docs.grok.com/build/features/skills-plugins-marketplaces) - Official docs on Grok Build skills, plugin formats, and git-hosted marketplaces added with grok plugin marketplace add. (`grok-build`, `skills`, `plugins`, `marketplaces`)

### MCP

- [MCP in Grok Build](https://docs.grok.com/build/agents-window/mcp) - Docs for connecting Grok Build to MCP servers over stdio, SSE, and Streamable HTTP, with OAuth and one-click installs. (`grok-build`, `mcp`, `integrations`)

### Features

- [Cloud Agents: Mac VMs and Android Emulators](https://grok.com/news/grok-build-adds-mac-vms) [beta] - December 17, 2026 update giving Cloud Agents macOS VMs (beta) with Xcode and iOS Simulator, plus Android emulator support via nested virtualization. (`grok-build`, `cloud-agents`, `macos`, `ios`, `android`)
- [Grok Build Automations](https://docs.grok.com/build/agents-window/cloud-agent/automations) - Scheduled or event-triggered (GitHub, GitLab, Slack, Linear, webhooks) Cloud Agent runs in Grok Build. (`grok-build`, `automations`, `cloud-agents`)
- [Grok Build Enterprise Updates (Dec 2026)](https://grok.com/news/grok-build-enterprise-updates) - December 16, 2026 release adding Windows cloud agent VMs (beta), environments-as-code, HTTP secrets, custom RBAC, and a Project API. (`grok-build`, `enterprise`, `cloud-agents`, `changelog`)

### Resources

- [AGENTS.md & Project Rules (Grok Build)](https://docs.grok.com/build/features/project-rules) - Docs on configuring Grok Build with AGENTS.md, .grok/rules/, and .cursor/rules/*.mdc rule files. (`grok-build`, `rules`, `agents-md`)
- [Awesome Cursor Rules](https://github.com/PatrickJS/awesome-cursorrules) - Community collection of .cursor/rules .mdc rule files for Cursor / Grok Build, organized by language and framework. (`grok-build`, `cursor`, `rules`, `community`)
- [Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build) - Announcement (November 30, 2026) that Cursor was renamed Grok Build, with the Cursor app becoming the Grok Build desktop app. (`grok-build`, `cursor`, `rebrand`, `announcement`)
- [Grok Build Directory source (cursor/community-plugins)](https://github.com/cursor/community-plugins) - Source for the Grok Build Directory (grok-build.directory), the directory of plugins submitted by the Grok Build (formerly Cursor) community. (`grok-build`, `cursor`, `plugins`, `community`)
- [Grok Build Plugin Marketplace (repo)](https://github.com/xai-org/plugin-marketplace) - Official marketplace repository cataloging Grok Build plugins that bundle skills, commands, agents, hooks, MCP servers, and LSP configs. (`grok-build`, `plugins`, `marketplace`)

## OpenAI

OpenAI API clients, the Agents SDK, Codex, the Responses and Realtime APIs, skills, and notable official projects.

Full page: [`docs/openai.md`](docs/openai.md).

### SDKs

- [OpenAI Agents SDK (Python)](https://github.com/openai/openai-agents-python) - Lightweight framework for multi-agent workflows with agents, handoffs, guardrails, sessions, and tracing. (`openai`, `agents-sdk`, `python`, `multi-agent`)
- [OpenAI Agents SDK (TypeScript)](https://github.com/openai/openai-agents-js) - TypeScript Agents SDK for multi-agent, sandbox, and realtime voice agents. (`openai`, `agents-sdk`, `typescript`, `voice`)
- [OpenAI Node SDK](https://github.com/openai/openai-node) - Official JavaScript/TypeScript library for the OpenAI API. (`openai`, `sdk`, `typescript`, `api`)
- [OpenAI Python SDK](https://github.com/openai/openai-python) - Official Python library for the OpenAI API with sync and async clients. (`openai`, `sdk`, `python`, `api`)

### APIs

- [GPT-Live Realtime API](https://developers.openai.com/api/docs/guides/live) - Guide to GPT-Live full-duplex realtime sessions; GPT-Live-1.2 (December 18, 2026) adds live video input over WebRTC. (`openai`, `realtime`, `voice`, `video`)
- [OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents-api/overview) [beta] - Public-beta managed Codex harness API for durable cloud agent sessions with sandboxed execution, MCP tools, and streamed events. (`openai`, `agents-api`, `agents`, `beta`)
- [OpenAI Decisions API](https://developers.openai.com/api/docs/guides/decisions) - Generally available API that answers typed predicate, choice, and score questions over text, image, or JSON input, faster than the Responses API. (`openai`, `decisions-api`, `classification`, `evaluation`)
- [OpenAI Responses API](https://developers.openai.com/api/reference/responses/overview/) - OpenAI's primary API for generating model responses with built-in tools, state, and streaming. (`openai`, `responses-api`, `api`)

### CLIs

- [OpenAI Codex CLI](https://github.com/openai/codex) - OpenAI's open-source coding agent that runs in the terminal, with skills, plugins, and MCP support. (`openai`, `codex`, `cli`, `coding-agent`)

### Libraries

- [OpenAI Codex GitHub Action](https://github.com/openai/codex-action) - GitHub Action for running Codex in CI workflows. (`openai`, `codex`, `github-actions`, `ci`)

### Skills

- [Awesome Codex Skills](https://github.com/composio-community/awesome-codex-skills) - Community-curated list of practical Codex skills for automating workflows across the Codex CLI and API. (`openai`, `codex`, `skills`, `community`)

### MCP

- [OpenAI Apps SDK Examples](https://github.com/openai/openai-apps-sdk-examples) - Example MCP servers and widget UIs for building ChatGPT apps with the Apps SDK. (`openai`, `apps-sdk`, `chatgpt`, `mcp`)

### Resources

- [OpenAI Community Plugins](https://github.com/openai/community-plugins) - Public, Git-backed marketplace of Codex plugins packaged with manifests, setup guides, tests, and licenses. (`openai`, `codex`, `plugins`, `community`)
- [OpenAI Plugins](https://github.com/openai/plugins) - OpenAI's official plugin repository and default Codex plugin marketplace, bundling skills, app integrations, and MCP configs. (`openai`, `codex`, `plugins`, `skills`, `marketplace`)

## Cross-ecosystem

Shared standards and bridges used across Claude, Grok Build, and OpenAI, including MCP and Agent Skills.

Full page: [`docs/cross-ecosystem.md`](docs/cross-ecosystem.md).

### SDKs

- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Official Python SDK for building MCP servers and clients over stdio, Streamable HTTP, or SSE. (`mcp`, `sdk`, `python`)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Official TypeScript SDK for building MCP servers and clients. (`mcp`, `sdk`, `typescript`)

### Frameworks

- [Vercel AI SDK](https://github.com/vercel/ai) - Provider-agnostic TypeScript toolkit for building AI apps and agents across OpenAI, Anthropic, and other providers. (`ai-sdk`, `typescript`, `multi-provider`, `framework`)

### Libraries

- [LiteLLM](https://github.com/BerriAI/litellm) - Open-source SDK and proxy exposing 100+ LLM providers, including OpenAI and Anthropic, through one OpenAI-compatible interface. (`litellm`, `gateway`, `proxy`, `multi-provider`)

### Skills

- [Agent Skills Open Standard](https://agentskills.io/home) ([repo](https://github.com/agentskills/agentskills)) - Open standard for portable agent skills (a folder with SKILL.md), originally from Anthropic and adopted by Claude, Codex, and Grok Build/Cursor. (`agent-skills`, `standard`, `skills`)
- [Awesome Agent Skills](https://github.com/VoltAgent/awesome-agent-skills) - Curated collection of 1,000+ official and community agent skills compatible with Claude Code, Codex, Cursor, and other agents. (`agent-skills`, `awesome-list`, `community`)

### MCP

- [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) - Large community-curated list of MCP server implementations across many categories. (`mcp`, `servers`, `awesome-list`, `community`)
- [MCP Apps Extension](https://github.com/modelcontextprotocol/ext-apps) - MCP extension specification letting servers deliver interactive HTML UI resources to hosts in sandboxed iframes. (`mcp`, `apps`, `ui`, `extension`)
- [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) - Official reference implementations of Model Context Protocol servers such as Fetch, Filesystem, Git, Memory, and Time. (`mcp`, `servers`, `reference`)

### Resources

- [AGENTS.md](https://agents.md/) ([repo](https://github.com/agentsmd/agents.md)) - Open Markdown format for giving coding agents project instructions, supported by Codex, Cursor/Grok Build, Claude Code, and others. (`agents-md`, `standard`, `rules`)
