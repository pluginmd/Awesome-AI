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
| Claude / Anthropic | 29 | 28 | 1 | 0 |
| Grok Build | 14 | 14 | 0 | 0 |
| OpenAI | 22 | 21 | 0 | 1 |
| Cross-ecosystem | 10 | 10 | 0 | 0 |
| **Total** | **75** | **73** | **1** | **1** |

## Ecosystem pages

- [Claude / Anthropic](docs/claude.md) (29)
- [Grok Build](docs/grok-build.md) (14)
- [OpenAI](docs/openai.md) (22)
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

- [Anthropic SDK for C#](https://github.com/anthropics/anthropic-sdk-csharp) - Official C# client for Anthropic's Claude platform APIs, including the Messages API. (`sdk`, `csharp`, `api`)
- [Anthropic SDK for Go](https://github.com/anthropics/anthropic-sdk-go) - Official Go client for Anthropic's Claude platform APIs, including the Messages API. (`sdk`, `go`, `api`)
- [Anthropic SDK for Java](https://github.com/anthropics/anthropic-sdk-java) - Official Java client for Anthropic's Claude platform APIs, including the Messages API. (`sdk`, `java`, `api`)
- [Anthropic SDK for PHP](https://github.com/anthropics/anthropic-sdk-php) - Official PHP client for Anthropic's Claude platform APIs, including the Messages API. (`sdk`, `php`, `api`)
- [Anthropic SDK for Python](https://github.com/anthropics/anthropic-sdk-python) - Official Python client for the Claude API, including the Messages API and the rest of the platform surface. (`sdk`, `python`, `api`)
- [Anthropic SDK for Ruby](https://github.com/anthropics/anthropic-sdk-ruby) - Official Ruby client for Anthropic's Claude platform APIs, including the Messages API. (`sdk`, `ruby`, `api`)
- [Anthropic SDK for Rust](https://github.com/anthropics/anthropic-sdk-rust) [beta] - Official Rust client for the Claude API. Anthropic publishes this library as a public beta. (`sdk`, `rust`, `api`)
- [Anthropic SDK for TypeScript](https://github.com/anthropics/anthropic-sdk-typescript) - Official TypeScript client for Anthropic's Claude platform APIs, including the Messages API. (`sdk`, `typescript`, `api`)
- [Claude Agent SDK for Python](https://github.com/anthropics/claude-agent-sdk-python) - Official Python SDK for the Claude Agent SDK, including tools, hooks, permissions, sessions, and in-process MCP servers. (`sdk`, `python`, `agents`)
- [Claude Agent SDK for TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript) - Official TypeScript SDK for building programmatic agents with the Claude Agent SDK and Claude Code's tool runtime. (`sdk`, `typescript`, `agents`)

### APIs

- [Claude Agent Skills API](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) - Claude Platform documentation for Agent Skills, including prebuilt skills and custom skills used through the API. (`skills`, `api`, `docs`)
- [Claude API](https://platform.claude.com/docs/en/api/overview) - Overview of the Claude API, including Messages, batches, files, skills, and the beta agents and sessions APIs. (`api`, `docs`, `messages`)
- [Claude Messages API](https://platform.claude.com/docs/en/api/messages/create) - API reference for POST /v1/messages, the endpoint that sends a conversation turn to Claude and returns the next message. (`api`, `messages`, `docs`)

### CLIs

- [Anthropic CLI](https://github.com/anthropics/anthropic-cli) - Official command-line client for calling the Claude API from scripts and terminals. (`cli`, `api`)
- [Claude Code](https://github.com/anthropics/claude-code) - Anthropic's terminal coding agent. It reads a repository, edits files, runs commands, and works through git from natural-language instructions. (`claude-code`, `cli`, `agent`)

### Libraries

- [Sandbox Runtime](https://github.com/anthropics/sandbox-runtime) - Lightweight sandbox from Anthropic that applies filesystem and network limits to a process without a container. (`sandbox`, `security`)

### Skills

- [Anthropic Agent Skills](https://github.com/anthropics/skills) - Anthropic's public Agent Skills repository, with example skills and the document skills Claude uses for office files. (`skills`, `agents`, `claude-code`)

### Features

- [Claude Code Action](https://github.com/anthropics/claude-code-action) - Official GitHub Action that runs Claude Code on pull requests and other repository workflows. (`github-actions`, `claude-code`)
- [Claude Code Security Review](https://github.com/anthropics/claude-code-security-review) - Official GitHub Action that asks Claude to review pull request diffs for security vulnerabilities. (`security`, `github-actions`, `claude-code`)

### Resources

- [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code) - Community-curated list of Claude Code skills, agents, status lines, and developer tools. Independent of Anthropic. (`awesome-list`, `community`, `claude-code`)
- [Awesome Claude Skills](https://github.com/ComposioHQ/awesome-claude-skills) - Community-curated list of Claude skills and workflow resources for Claude and Claude Code. (`awesome-list`, `community`, `skills`)
- [Claude Agent SDK Demos](https://github.com/anthropics/claude-agent-sdk-demos) - Official example applications that show how to build end-to-end agents with the Claude Agent SDK. (`agents`, `examples`)
- [Claude Code Docs](https://code.claude.com/docs/en/overview) - Official Claude Code documentation for installation, daily workflows, MCP, skills, and the rest of the product surface. (`claude-code`, `docs`)
- [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks) - Official notebooks and recipes that demonstrate practical ways to build with the Claude API. (`examples`, `cookbooks`)
- [Claude Plugins (Community)](https://github.com/anthropics/claude-plugins-community) - Read-only mirror of community plugins for Claude Cowork and Claude Code. (`plugins`, `community`, `claude-code`)
- [Claude Plugins (Official)](https://github.com/anthropics/claude-plugins-official) - Anthropic-managed directory of plugins maintained for Claude Code and distributed through the official plugin marketplace. (`plugins`, `claude-code`)
- [Claude Quickstarts](https://github.com/anthropics/claude-quickstarts) - Official starter projects that help developers build and deploy applications on the Claude API. (`examples`, `quickstart`)
- [Knowledge Work Plugins](https://github.com/anthropics/knowledge-work-plugins) - Official open-source plugins intended for knowledge workers using Claude Cowork. (`plugins`, `cowork`)
- [Prompt Engineering Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) - Anthropic's interactive tutorial for learning prompt engineering patterns and exercises with Claude. (`prompting`, `tutorial`)

## Grok Build

Grok Build, formerly Cursor: the editor, the grok CLI, skills, plugins, rules, Cloud Agents, and community resources.

Full page: [`docs/grok-build.md`](docs/grok-build.md).

### SDKs

- [Cursor SDK Bridge](https://github.com/cursor/sdk-bridge) - Protobuf protocol and local bridge for driving Cursor agents from additional languages, alongside the official TypeScript and Python SDKs. (`sdk`, `protocol`)
- [Grok Build Agent SDK CLI](https://docs.grok.com/build/agents-window/agent-sdk/reference/cli) - Command reference for the Grok Build Agent SDK CLI, including local runs, sessions, and hosted deployments. (`sdk`, `cli`, `docs`)

### CLIs

- [Grok Build](https://github.com/xai-org/grok-build) - Official source for the Grok Build terminal agent and grok CLI, including MCP, skills, plugins, hooks, and headless mode. (`cli`, `agent`, `mcp`)

### Features

- [Grok Build CLI](https://docs.grok.com/build/whats-new) - Guide to the unified Grok Build CLI, including install paths, agent messaging, and handing a session to a cloud agent. (`cli`, `docs`, `cloud-agents`)
- [Grok Build Cloud Agents](https://docs.grok.com/build/agents-window/cloud-agent) - Documentation for Grok Build Cloud Agents, which run in isolated cloud VMs with repository, MCP, and team access. (`cloud-agents`, `docs`, `mcp`)
- [Grok Build Skills and Plugins](https://docs.grok.com/build/features/skills-plugins-marketplaces) - Documentation for how Grok Build discovers skills and loads plugins from local paths and marketplaces. (`skills`, `plugins`, `docs`)

### Resources

- [Awesome Cursor Rules](https://github.com/sanjeed5/awesome-cursor-rules-mdc) - Community-curated collection of Cursor rules files for the Grok Build editor, published as .mdc rules. (`rules`, `community`, `awesome-list`)
- [Cursor Community Plugins](https://github.com/cursor/community-plugins) - Community-written plugins distributed for the Grok Build editor marketplace, formerly Cursor. (`plugins`, `community`)
- [Cursor Cookbook](https://github.com/cursor/cookbook) - Official examples for Cursor hooks, self-hosted Cloud Agents, an agent-readiness skill, and the Cursor SDK. (`examples`, `cloud-agents`, `sdk`)
- [Cursor Plugin Template](https://github.com/cursor/plugin-template) - Official template repository for creating and publishing a plugin to the Grok Build editor marketplace. (`plugins`, `template`)
- [Cursor Plugins](https://github.com/cursor/plugins) - Official plugin specification and first-party plugins for the Grok Build editor marketplace, formerly Cursor. (`plugins`, `marketplace`)
- [Grok Build Agents Window](https://docs.grok.com/build) - Documentation home for the Grok Build Agents Window. The former Cursor docs address, cursor.com/docs, redirects here. (`docs`, `agents-window`, `cursor`)
- [Grok Build Plugins Reference](https://docs.grok.com/build/agents-window/reference/plugins) - Authoring reference for Grok Build plugins, covering Agent Plugins manifests and the .cursor-plugin package format. (`plugins`, `docs`)
- [xAI Plugin Marketplace](https://github.com/xai-org/plugin-marketplace) - Official plugin marketplace catalog for the Grok Build CLI, including first-party plugins and indexed third-party sources. (`plugins`, `marketplace`, `cli`)

## OpenAI

OpenAI API clients, the Agents SDK, Codex, the Responses and Realtime APIs, skills, and notable official projects.

Full page: [`docs/openai.md`](docs/openai.md).

### SDKs

- [OpenAI .NET SDK](https://github.com/openai/openai-dotnet) - Official .NET library for calling the OpenAI platform APIs from C# and other .NET languages. (`sdk`, `dotnet`, `api`)
- [OpenAI Go SDK](https://github.com/openai/openai-go) - Official Go library for calling the OpenAI platform APIs from services and command-line tools. (`sdk`, `go`, `api`)
- [OpenAI Java SDK](https://github.com/openai/openai-java) - Official Java library for calling the OpenAI platform APIs from JVM applications. (`sdk`, `java`, `api`)
- [OpenAI Node SDK](https://github.com/openai/openai-node) - Official JavaScript and TypeScript library for the OpenAI platform APIs, including the Responses API. (`sdk`, `javascript`, `api`)
- [OpenAI Python SDK](https://github.com/openai/openai-python) - Official Python library for the OpenAI API. The Responses API is the primary interface the library documents. (`sdk`, `python`, `api`)

### APIs

- [OpenAI OpenAPI Specification](https://github.com/openai/openai-openapi) - Machine-readable OpenAPI specification for the OpenAI platform API, maintained in the official openai-openapi repository. (`openapi`, `api`)
- [OpenAI Realtime API](https://developers.openai.com/api/docs/guides/realtime) - Official guide to the OpenAI Realtime API, used for low-latency speech and text sessions over a persistent connection. (`api`, `realtime`, `docs`)
- [OpenAI Responses API](https://developers.openai.com/api/reference/resources/responses) - Official reference for the OpenAI Responses API, the primary endpoint for model responses and built-in tools. (`api`, `responses`, `docs`)

### CLIs

- [Codex](https://github.com/openai/codex) - Official Codex coding agent for the terminal. The repository also contains the Codex Python and TypeScript SDKs. (`codex`, `cli`, `agent`)
- [Codex Security](https://github.com/openai/codex-security) - Official Codex Security CLI and TypeScript SDK for finding, validating, and fixing security vulnerabilities. (`security`, `cli`, `codex`)

### Frameworks

- [OpenAI Agents SDK for JavaScript](https://github.com/openai/openai-agents-js) - Official JavaScript framework for multi-agent workflows and realtime voice agents on the OpenAI platform. (`agents`, `javascript`, `voice`)
- [OpenAI Agents SDK for Python](https://github.com/openai/openai-agents-python) - Official Python framework for multi-agent workflows, with tools, handoffs, guardrails, sessions, and tracing. (`agents`, `python`, `framework`)
- [OpenAI Evals](https://github.com/openai/evals) - OpenAI's framework and open registry for evaluating language models and systems built on them. (`evals`, `framework`)
- [Swarm](https://github.com/openai/swarm) [deprecated] - Educational multi-agent orchestration framework from OpenAI. The Agents SDK is the maintained successor. (`agents`, `framework`)
- [Symphony](https://github.com/openai/symphony) - OpenAI project that turns tracked work into isolated, autonomous implementation runs for coding agents. (`agents`, `orchestration`)

### Libraries

- [tiktoken](https://github.com/openai/tiktoken) - Official high-performance byte-pair-encoding tokenizer for OpenAI models, published as the tiktoken library. (`tokenizer`, `library`)

### Skills

- [Codex Skills](https://github.com/openai/skills) - Official skills catalog for Codex, published by OpenAI for reuse across coding-agent workflows. (`skills`, `codex`)

### MCP

- [MCP Filesystem Tools](https://github.com/openai/mcpfs) - OpenAI's MCP filesystem tools for exposing file operations through the Model Context Protocol. (`mcp`, `filesystem`)

### Resources

- [gpt-oss](https://github.com/openai/gpt-oss) - Open-weight language models from OpenAI, including gpt-oss-120b and gpt-oss-20b, with reference code. (`models`, `open-weights`)
- [OpenAI Cookbook](https://github.com/openai/openai-cookbook) - Official collection of examples and guides for common OpenAI API tasks, from prompting through tool use. (`examples`, `cookbook`)
- [OpenAI Realtime Agents](https://github.com/openai/openai-realtime-agents) - Official sample agents that demonstrate advanced voice and tool patterns on top of the OpenAI Realtime API. (`examples`, `realtime`, `agents`)
- [OpenAI Realtime Console](https://github.com/openai/openai-realtime-console) - Official React app for inspecting, building, and debugging sessions on the OpenAI Realtime API. (`examples`, `realtime`)

## Cross-ecosystem

Shared standards and bridges used across Claude, Grok Build, and OpenAI, including MCP and Agent Skills.

Full page: [`docs/cross-ecosystem.md`](docs/cross-ecosystem.md).

### SDKs

- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Official Python SDK for implementing Model Context Protocol servers and clients. (`mcp`, `sdk`, `python`)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Official TypeScript SDK for implementing Model Context Protocol servers and clients. (`mcp`, `sdk`, `typescript`)

### CLIs

- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Official tools for inspecting and testing Model Context Protocol servers during development. (`mcp`, `inspector`)

### MCP

- [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) - Reference MCP server implementations maintained by the Model Context Protocol organization. (`mcp`, `servers`)
- [MCP Registry](https://github.com/modelcontextprotocol/registry) - Community registry service for publishing and discovering Model Context Protocol servers. (`mcp`, `registry`)
- [Model Context Protocol](https://modelcontextprotocol.io) ([repo](https://github.com/modelcontextprotocol/modelcontextprotocol)) - Documentation and specification for the Model Context Protocol, the open standard for connecting agents to tools and data. (`mcp`, `spec`, `docs`)

### Features

- [Codex Plugin for Claude Code](https://github.com/openai/codex-plugin-cc) - Official OpenAI plugin that lets Claude Code send code review and delegated tasks to Codex. (`claude-code`, `codex`, `plugins`)
- [Grok Build Plugin for Claude Code](https://github.com/xai-org/grok-build-plugin-cc) - Official xAI plugin that lets Claude Code delegate review, rescue, and session transfer to the Grok Build CLI. (`claude-code`, `grok-build`, `plugins`)

### Resources

- [Agent Skills Specification](https://agentskills.io) ([repo](https://github.com/agentskills/agentskills)) - Vendor-neutral specification for Agent Skills, the package format used by Claude, Codex, Grok Build, and other agents. (`skills`, `spec`)
- [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) - Large community-curated directory of Model Context Protocol servers across many products and vendors. (`mcp`, `awesome-list`, `community`)
