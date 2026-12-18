# awesome-ai

A curated directory of AI engineering tools, organized by what they are for. Each link goes to the project itself.

## Contents

- [Local Models & Inference](#local-models) (12)
- [MCPs & Protocol Tools](#mcps) (17)
- [Coding Agents & AI IDEs](#coding-agents) (13)
- [Harness Engineering](#harness-engineering) (18)
- [Skills, Plugins & Rules](#skills-and-plugins) (15)
- [SDKs, APIs & Routers](#sdks-and-apis) (16)
- [Agent Frameworks & Orchestration](#agent-frameworks) (14)
- [Evals, Observability & Memory](#evals-and-observability) (13)

<a id="local-models"></a>

## Local Models & Inference

Runtimes and engines for running, serving, and fine-tuning models on your own hardware.

- [Ollama](https://github.com/ollama/ollama) - Run and serve open-weight LLMs locally with a simple CLI and REST API. (`ollama`, `local`, `inference`)
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - C/C++ inference engine for GGUF models on CPU and GPU, with an OpenAI-compatible server. (`llama-cpp`, `gguf`, `inference`)
- [vLLM](https://github.com/vllm-project/vllm) - High-throughput LLM serving engine with PagedAttention and an OpenAI-compatible API. (`vllm`, `serving`, `inference`)
- [SGLang](https://github.com/sgl-project/sglang) - Fast serving framework for LLMs and multimodal models with RadixAttention prefix caching. (`sglang`, `serving`, `inference`)
- [MLX](https://github.com/ml-explore/mlx) - Apple's array framework for machine learning on Apple silicon. (`mlx`, `apple-silicon`)
- [MLX LM](https://github.com/ml-explore/mlx-lm) - Run, fine-tune, and quantize LLMs on Apple silicon with MLX. (`mlx`, `apple-silicon`, `fine-tuning`)
- [Hugging Face Transformers](https://github.com/huggingface/transformers) - Model-definition library for running and training thousands of open text, vision, and multimodal models. (`huggingface`, `transformers`, `models`)
- [Unsloth](https://github.com/unslothai/unsloth) - Faster, lower-memory fine-tuning and RL of open models, plus local inference. (`unsloth`, `fine-tuning`, `local`)
- [LocalAI](https://github.com/mudler/LocalAI) - Self-hosted OpenAI-compatible API serving local LLMs, image, audio, and embedding models. (`localai`, `openai-compatible`, `self-hosted`)
- [LiteRT](https://github.com/google-ai-edge/LiteRT) - Google's on-device runtime (formerly TensorFlow Lite) for running models on mobile, desktop, and edge. (`litert`, `on-device`, `edge`)
- [LM Studio CLI (lms)](https://github.com/lmstudio-ai/lms) - Command-line tool to download, load, and serve local models managed by LM Studio. (`lm-studio`, `cli`, `local`)
- [llamafile](https://github.com/mozilla-ai/llamafile) - Distribute and run an LLM as a single executable file across platforms. (`llamafile`, `single-file`, `local`)

<a id="mcps"></a>

## MCPs & Protocol Tools

The Model Context Protocol specification, official SDKs, and servers that expose tools to hosts.

- [Model Context Protocol Specification](https://github.com/modelcontextprotocol/modelcontextprotocol) - Specification, schema, and docs for the Model Context Protocol. (`mcp`, `specification`, `protocol`)
- [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) - Official reference MCP servers such as Fetch, Filesystem, Git, Memory, and Time. (`mcp`, `servers`, `reference`)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Official TypeScript SDK for building MCP servers and clients. (`mcp`, `sdk`, `typescript`)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Official Python SDK for building MCP servers and clients over stdio, Streamable HTTP, or SSE. (`mcp`, `sdk`, `python`)
- [MCP Apps](https://github.com/modelcontextprotocol/ext-apps) - MCP extension letting servers deliver interactive HTML UI resources to hosts in sandboxed iframes. (`mcp`, `apps`, `ui`)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visual testing tool for inspecting and debugging MCP servers. (`mcp`, `inspector`, `debugging`)
- [MCP Registry](https://github.com/modelcontextprotocol/registry) - Official registry service for discovering published MCP servers. (`mcp`, `registry`, `discovery`)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) - MCP server that gives agents browser automation through Playwright's accessibility snapshots. (`mcp`, `browser`, `playwright`)
- [GitHub MCP Server](https://github.com/github/github-mcp-server) - GitHub's official MCP server for repos, issues, pull requests, and Actions. (`mcp`, `github`)
- [Context7](https://github.com/upstash/context7) - MCP server that pulls up-to-date, version-specific library docs into an agent's context. (`mcp`, `documentation`, `context`)
- [FastMCP](https://github.com/PrefectHQ/fastmcp) - Pythonic framework for building MCP servers and clients quickly. (`mcp`, `python`, `framework`)
- [Sentry MCP](https://github.com/getsentry/toolkit) - Sentry's agentic tooling, including its MCP server for querying errors and issues. (`mcp`, `sentry`, `observability`)
- [Supabase MCP](https://github.com/supabase/mcp) - Official MCP server for managing Supabase projects, databases, and edge functions. (`mcp`, `supabase`, `database`)
- [Cloudflare MCP Server](https://github.com/cloudflare/mcp-server-cloudflare) - Cloudflare's MCP servers for managing Workers, DNS, and other Cloudflare resources. (`mcp`, `cloudflare`)
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) - MCP server letting agents inspect, debug, and profile pages in Chrome DevTools. (`mcp`, `chrome`, `devtools`)
- [OpenAI Apps SDK Examples](https://github.com/openai/openai-apps-sdk-examples) - Example MCP servers and widget UIs for building ChatGPT apps with the Apps SDK. (`openai`, `apps-sdk`, `mcp`)
- [Claude MCP Connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) - Lets the Claude Messages API call tools on remote MCP servers directly, without building an MCP client. (`anthropic`, `mcp`, `api`)

<a id="coding-agents"></a>

## Coding Agents & AI IDEs

Terminal and editor products for writing, reviewing, and shipping code with a model.

- [Claude Code](https://github.com/anthropics/claude-code) - Anthropic's agentic coding tool for the terminal, IDE, and web, with skills, plugins, hooks, MCP, and subagents. (`anthropic`, `claude-code`, `coding-agent`)
- [Grok Build](https://github.com/xai-org/grok-build) - Open-source Rust coding agent harness and terminal UI for Grok Build, with interactive, headless, and ACP editor modes. (`grok-build`, `cli`, `rust`)
- [OpenAI Codex CLI](https://github.com/openai/codex) - OpenAI's open-source coding agent that runs in the terminal, with skills, plugins, and MCP support. (`openai`, `codex`, `coding-agent`)
- [Aider](https://github.com/Aider-AI/aider) - Terminal pair-programming agent that edits code in a local git repo with many LLM providers. (`aider`, `coding-agent`, `git`)
- [Cline](https://github.com/cline/cline) - Autonomous coding agent for the IDE and CLI that plans and executes multi-step tasks with approval. (`cline`, `coding-agent`, `ide`)
- [OpenHands](https://github.com/OpenHands/OpenHands) - Open platform for AI software-development agents that edit code, run commands, and browse the web. (`openhands`, `coding-agent`)
- [Roo Code](https://github.com/RooCodeInc/Roo-Code) - Editor-based coding agent with specialized modes for planning, coding, and debugging. (`roo-code`, `coding-agent`, `ide`)
- [Goose](https://github.com/aaif-goose/goose) - Open-source extensible AI agent that installs, executes, edits, and tests code, with MCP extensions. (`goose`, `coding-agent`, `mcp`)
- [Claude Code Action](https://github.com/anthropics/claude-code-action) - GitHub Action that runs Claude Code in CI to respond to @claude mentions, review PRs, and implement changes. (`anthropic`, `github-actions`, `ci`)
- [Codex Action](https://github.com/openai/codex-action) - GitHub Action for running Codex in CI workflows. (`openai`, `codex`, `github-actions`)
- [OpenCode](https://github.com/anomalyco/opencode) - Open-source terminal coding agent that works with many model providers. (`opencode`, `coding-agent`, `terminal`)
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Google's open-source terminal AI agent powered by Gemini. (`gemini`, `cli`, `coding-agent`)
- [Crush](https://github.com/charmbracelet/crush) - Terminal coding agent from Charm that connects any model to your tools and codebase. (`crush`, `coding-agent`, `terminal`)

<a id="harness-engineering"></a>

## Harness Engineering

Sandboxes, agent loops, computer-use runtimes, and durable execution for agents.

- [E2B](https://github.com/e2b-dev/e2b) - Open-source SDK and platform for spinning up secure, isolated sandboxes where AI agents run code and tools. (`sandbox`, `code-execution`, `firecracker`, `agents`)
- [Microsandbox](https://github.com/superradcompany/microsandbox) - Local-first microVM runtime for running untrusted agent-generated code in lightweight, isolated sandboxes. (`sandbox`, `microvm`, `local-first`, `code-execution`)
- [Kubernetes Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox) - Kubernetes SIG project for managing isolated, stateful sandbox workloads for AI agent runtimes and reinforcement learning. (`sandbox`, `kubernetes`, `isolation`, `runtime`)
- [Google AX (Agent Executor)](https://github.com/google/ax) [beta] - Google's declarative orchestrator that sandboxes agentic tasks with workspaces and runs them at cluster scale. (`sandbox`, `orchestration`, `runtime`, `google`)
- [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) - Radically simple ~100-line agent harness from the SWE-agent team that solves GitHub issues and runs shell tasks, scoring 74%+ on SWE-bench Verified. (`harness`, `agent-loop`, `swe-bench`, `coding-agent`)
- [Pi](https://github.com/earendil-works/pi) - Minimal, extensible agent harness and coding agent CLI with a unified LLM API, agent loop, TUI, and packages for extensions, skills, and prompts. (`harness`, `agent-loop`, `coding-agent`, `extensions`)
- [Deep Agents](https://github.com/langchain-ai/deepagents) - LangChain's batteries-included, model-agnostic agent harness with sub-agents, pluggable filesystems and sandboxes, context management, and memory. (`harness`, `sub-agents`, `context-management`, `langgraph`)
- [Harbor](https://github.com/harbor-framework/harbor) - Evaluation and optimization harness from the Terminal-Bench creators that runs agents like Claude Code, Codex CLI, and OpenHands across thousands of sandboxed environments. (`harness`, `terminal-bench`, `evaluation`, `sandboxes`)
- [Browser Use](https://github.com/browser-use/browser-use) - Open-source browser harness that lets LLMs perceive and operate real Chrome sessions, with stealth infrastructure for bot-resistant automation. (`browser`, `computer-use`, `automation`, `agents`)
- [Stagehand](https://github.com/browserbase/stagehand) - Browserbase's SDK for AI-driven browser automation that combines natural-language actions with code for reliable web interaction and extraction. (`browser`, `automation`, `sdk`, `browserbase`)
- [Cua](https://github.com/trycua/cua) - Open-source computer-use stack with cross-OS desktop drivers, sandboxed VMs, and benchmarks for training and evaluating computer-use agents. (`computer-use`, `sandbox`, `desktop`, `benchmarks`)
- [Steel Browser](https://github.com/steel-dev/steel-browser) - Self-hostable, batteries-included browser sandbox API for AI agents with session management, proxies, and live view. (`browser`, `sandbox`, `sessions`, `self-hosted`)
- [Temporal](https://github.com/temporalio/temporal) - Durable execution platform whose workflows make long-running agent loops crash-proof, with official integrations for agent SDKs. (`durable-execution`, `workflows`, `reliability`, `runtime`)
- [Restate](https://github.com/restatedev/restate) - Durable execution runtime that journals every LLM and tool step so agents resume exactly where they left off after failures. (`durable-execution`, `journaling`, `reliability`, `agents`)
- [Cloudflare Agents SDK](https://github.com/cloudflare/agents) - SDK for building stateful agents on Cloudflare Durable Objects, with scheduling, state sync, and durable execution fibers. (`durable-execution`, `agents`, `cloudflare`, `stateful`)
- [Claude Autonomous Coding Harness](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous-coding) - Anthropic's reference two-agent harness (initializer plus coding agent) for long-running autonomous coding across multiple sessions with the Claude Agent SDK. (`harness`, `long-running`, `claude-agent-sdk`, `reference`)
- [Anthropic: Effective Harnesses for Long-Running Agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) - Anthropic engineering guide on designing harnesses that keep agents making incremental progress across context windows and sessions. (`guide`, `harness-engineering`, `long-running`, `context`)
- [OpenAI: Harness Engineering](https://openai.com/index/harness-engineering/) - OpenAI's canonical post on harness engineering: building an agent-first repo with AGENTS.md maps, custom linters, and feedback loops so Codex agents ship reliably. (`guide`, `harness-engineering`, `codex`, `agent-first`)

<a id="skills-and-plugins"></a>

## Skills, Plugins & Rules

Portable skills, plugin marketplaces, and project instruction files.

- [Anthropic Agent Skills](https://github.com/anthropics/skills) - Anthropic's public Agent Skills, including document skills (docx, pdf, pptx, xlsx), each a folder with a SKILL.md. (`anthropic`, `skills`, `agent-skills`)
- [Claude Code Official Plugins](https://github.com/anthropics/claude-plugins-official) - Anthropic-maintained marketplace of Claude Code plugins, installed with /plugin install. (`anthropic`, `claude-code`, `plugins`)
- [Grok Build Plugin Marketplace](https://github.com/xai-org/plugin-marketplace) - Official marketplace cataloging Grok Build plugins that bundle skills, commands, agents, hooks, MCP servers, and LSP configs. (`grok-build`, `plugins`, `marketplace`)
- [Grok Build Community Plugins](https://github.com/cursor/community-plugins) - Source for the Grok Build Directory, the directory of plugins submitted by the Grok Build (formerly Cursor) community. (`grok-build`, `plugins`, `community`)
- [OpenAI Plugins](https://github.com/openai/plugins) - OpenAI's official plugin repository and default Codex plugin marketplace, bundling skills, app integrations, and MCP configs. (`openai`, `codex`, `plugins`)
- [OpenAI Community Plugins](https://github.com/openai/community-plugins) - Public, Git-backed marketplace of Codex plugins packaged with manifests, setup guides, tests, and licenses. (`openai`, `codex`, `plugins`)
- [Agent Skills Specification](https://github.com/agentskills/agentskills) - Open standard for portable agent skills (a folder with SKILL.md), adopted by Claude, Codex, and Grok Build. (`agent-skills`, `standard`)
- [AGENTS.md](https://github.com/agentsmd/agents.md) - Open Markdown format for giving coding agents project instructions, supported by Codex, Grok Build, Claude Code, and others. (`agents-md`, `standard`, `rules`)
- [Superpowers](https://github.com/obra/superpowers) - Agentic skills framework and development methodology (brainstorming, planning, TDD, debugging) for coding agents. (`skills`, `methodology`, `coding-agent`)
- [Hugging Face Skills](https://github.com/huggingface/skills) - Agent skills that give agents access to the Hugging Face ecosystem, such as datasets, training, and model publishing. (`huggingface`, `skills`)
- [Trail of Bits Skills](https://github.com/trailofbits/skills) - Security research, vulnerability detection, and audit workflow skills for coding agents. (`security`, `skills`, `audit`)
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) - Vercel's official collection of agent skills for React, Next.js, and web projects. (`vercel`, `skills`, `react`)
- [Cloudflare Skills](https://github.com/cloudflare/skills) - Skills for teaching agents how to build on Cloudflare Workers and related products. (`cloudflare`, `skills`)
- [Grok Build Skills & Plugins](https://docs.grok.com/build/features/skills-plugins-marketplaces) - Official docs on Grok Build skills, plugin formats, and git-hosted marketplaces. (`grok-build`, `skills`, `plugins`)
- [Grok Build Project Rules](https://docs.grok.com/build/features/project-rules) - Docs on configuring Grok Build with AGENTS.md, .grok/rules/, and .cursor/rules/*.mdc rule files. (`grok-build`, `rules`, `agents-md`)

<a id="sdks-and-apis"></a>

## SDKs, APIs & Routers

Client libraries, HTTP APIs, and gateways for calling models.

- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python) - Official Python client library for the Claude API. (`anthropic`, `sdk`, `python`)
- [Anthropic TypeScript SDK](https://github.com/anthropics/anthropic-sdk-typescript) - Official TypeScript/JavaScript client library for the Claude API. (`anthropic`, `sdk`, `typescript`)
- [Anthropic Rust SDK](https://github.com/anthropics/anthropic-sdk-rust) [beta] - Official Rust client for the Claude API, in public beta since December 16, 2026, with streaming, structured outputs, and OpenTelemetry tracing. (`anthropic`, `sdk`, `rust`)
- [OpenAI Python SDK](https://github.com/openai/openai-python) - Official Python library for the OpenAI API with sync and async clients. (`openai`, `sdk`, `python`)
- [OpenAI Node SDK](https://github.com/openai/openai-node) - Official JavaScript/TypeScript library for the OpenAI API. (`openai`, `sdk`, `typescript`)
- [Vercel AI SDK](https://github.com/vercel/ai) - Provider-agnostic TypeScript toolkit for building AI apps and agents across OpenAI, Anthropic, and other providers. (`ai-sdk`, `typescript`, `multi-provider`)
- [LiteLLM](https://github.com/BerriAI/litellm) - SDK and proxy exposing 100+ LLM providers through one OpenAI-compatible interface. (`litellm`, `gateway`, `proxy`)
- [Portkey AI Gateway](https://github.com/Portkey-AI/gateway) - Fast AI gateway routing to 200+ LLMs with fallbacks, retries, caching, and guardrails. (`gateway`, `router`, `multi-provider`)
- [xAI Python SDK](https://github.com/xai-org/xai-sdk-python) - Official xAI Python SDK for Grok models, including chat, tools, and structured outputs. (`xai`, `grok`, `sdk`, `python`)
- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) [beta] - Anthropic-hosted agent harness (beta) with managed sandboxes, sessions, built-in tools, and MCP support. (`anthropic`, `managed-agents`)
- [Grok Build TypeScript SDK](https://docs.grok.com/build/agents-window/sdk/typescript) - TypeScript SDK for creating and managing local and cloud Grok Build agents programmatically. (`grok-build`, `sdk`, `typescript`)
- [Grok Build Cloud Agents API](https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints) [beta] - REST API (public beta) to create cloud agents, enqueue runs, and manage automations. (`grok-build`, `api`, `cloud-agents`)
- [OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents-api/overview) [beta] - Public-beta managed Codex harness API for durable cloud agent sessions with sandboxed execution and MCP tools. (`openai`, `agents-api`)
- [OpenAI Responses API](https://developers.openai.com/api/reference/responses/overview/) - OpenAI's primary API for generating model responses with built-in tools, state, and streaming. (`openai`, `responses-api`)
- [OpenAI Decisions API](https://developers.openai.com/api/docs/guides/decisions) - API that answers typed predicate, choice, and score questions over text, image, or JSON input. (`openai`, `decisions-api`, `classification`)
- [GPT-Live API](https://developers.openai.com/api/docs/guides/live) - Full-duplex realtime sessions; GPT-Live-1.2 (December 18, 2026) adds live video input over WebRTC. (`openai`, `realtime`, `voice`, `video`)

<a id="agent-frameworks"></a>

## Agent Frameworks & Orchestration

Libraries for tools, handoffs, workflows, and multi-step orchestration.

- [Claude Agent SDK (Python)](https://github.com/anthropics/claude-agent-sdk-python) - Python SDK for building agents on the Claude Code agent loop, with custom tools, hooks, MCP, and sessions. (`anthropic`, `agent-sdk`, `python`)
- [Claude Agent SDK (TypeScript)](https://github.com/anthropics/claude-agent-sdk-typescript) - TypeScript SDK for building agents with the Claude Code harness. (`anthropic`, `agent-sdk`, `typescript`)
- [OpenAI Agents SDK (Python)](https://github.com/openai/openai-agents-python) - Lightweight framework for multi-agent workflows with agents, handoffs, guardrails, sessions, and tracing. (`openai`, `agents-sdk`, `python`)
- [OpenAI Agents SDK (TypeScript)](https://github.com/openai/openai-agents-js) - TypeScript Agents SDK for multi-agent, sandbox, and realtime voice agents. (`openai`, `agents-sdk`, `typescript`)
- [LangGraph](https://github.com/langchain-ai/langgraph) - Low-level orchestration framework for stateful, long-running agents as graphs. (`langgraph`, `orchestration`)
- [LangChain](https://github.com/langchain-ai/langchain) - Framework for building LLM apps and agents with models, tools, retrieval, and middleware. (`langchain`, `framework`)
- [PydanticAI](https://github.com/pydantic/pydantic-ai) - Type-safe Python agent framework from the Pydantic team with structured outputs and tool calling. (`pydantic`, `agents`, `python`)
- [CrewAI](https://github.com/crewAIInc/crewAI) - Framework for orchestrating role-playing autonomous agents that collaborate on tasks. (`crewai`, `multi-agent`)
- [Mastra](https://github.com/mastra-ai/mastra) - TypeScript framework for agents, workflows, memory, and evals. (`mastra`, `typescript`, `agents`)
- [AutoGen](https://github.com/microsoft/autogen) - Microsoft framework for programming multi-agent conversational applications. (`autogen`, `multi-agent`)
- [smolagents](https://github.com/huggingface/smolagents) - Minimal Hugging Face library for agents that act by writing and executing Python code. (`smolagents`, `code-agents`)
- [Google Agent Development Kit](https://github.com/google/adk-python) - Google's code-first Python toolkit for building, evaluating, and deploying agents. (`google`, `adk`, `agents`)
- [Strands Agents](https://github.com/strands-agents/harness-sdk) - Open-source SDK for production AI agents in Python and TypeScript, model- and cloud-agnostic. (`strands`, `agents`, `sdk`)
- [LlamaIndex](https://github.com/run-llama/llama_index) - Framework for building agents and RAG pipelines over private and enterprise data. (`llamaindex`, `rag`, `agents`)

<a id="evals-and-observability"></a>

## Evals, Observability & Memory

Tracing, evaluation, scoring, and memory for systems running in production.

- [Promptfoo](https://github.com/promptfoo/promptfoo) - CLI and library for testing and red-teaming LLM prompts, agents, and RAG pipelines. (`evals`, `red-teaming`)
- [Langfuse](https://github.com/langfuse/langfuse) - Open-source LLM engineering platform for tracing, evals, prompt management, and metrics. (`observability`, `tracing`, `evals`)
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) - Open-source AI observability and evaluation platform built on OpenTelemetry. (`observability`, `evals`, `opentelemetry`)
- [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) - UK AI Security Institute's framework for evaluating LLMs and agents. (`evals`, `safety`)
- [Mem0](https://github.com/mem0ai/mem0) - Memory layer that gives agents persistent, personalized long-term memory. (`memory`, `agents`)
- [Letta](https://github.com/letta-ai/letta) - Platform for building stateful agents with long-term memory. (`memory`, `stateful-agents`)
- [DeepEval](https://github.com/confident-ai/deepeval) - Pytest-style evaluation framework for LLM apps, agents, and RAG. (`evals`, `testing`)
- [W&B Weave](https://github.com/wandb/weave) - Toolkit for tracing, evaluating, and iterating on LLM applications. (`observability`, `evals`)
- [OpenLLMetry](https://github.com/traceloop/openllmetry) - OpenTelemetry-based observability for LLM apps across providers and frameworks. (`observability`, `opentelemetry`)
- [Ragas](https://github.com/vibrantlabsai/ragas) - Evaluation library for RAG pipelines and LLM applications. (`evals`, `rag`)
- [OpenAI Evals](https://github.com/openai/evals) - Framework from OpenAI for evaluating LLMs and building eval registries. (`openai`, `evals`)
- [Opik](https://github.com/comet-ml/opik) - Open-source platform for tracing, evaluating, and monitoring LLM apps and agents. (`observability`, `evals`)
- [Graphiti](https://github.com/getzep/graphiti) - Framework for building temporally-aware knowledge graphs as agent memory. (`memory`, `knowledge-graph`)
