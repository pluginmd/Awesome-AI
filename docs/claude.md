<!-- Generated from data/catalog.json by scripts/generate.py. Do not edit by hand. -->

# Claude / Anthropic

Claude Code, the Claude Agent SDK, Anthropic API clients, Agent Skills, plugins, and notable community indexes.

17 entries. [Back to the catalog index](../README.md).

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
