# CLAUDE.md — Entry point for Claude Code

Claude Code clients: please read [`AGENTS.md`](./AGENTS.md) first. That file is the Single Source of Truth for every AI agent in this repository.

## Minimal Quickstart

1. Read [`AGENTS.md`](./AGENTS.md) from top to bottom once.
2. Check the current project state in [`.agency/memory/context.md`](./.agency/memory/context.md).
3. The laws are in [`.agency/rules/architectural_laws.md`](./.agency/rules/architectural_laws.md) — Laws 1–9 are non-negotiable.
4. For your concrete task: find your role under [`.agency/roles/`](./.agency/roles/) and the matching workflow under [`.agency/workflows/`](./.agency/workflows/).

## Why this file exists

Claude Code historically looks up `CLAUDE.md` by convention. This file deliberately stays short and points at the universal `AGENTS.md` so the same blueprint works for Cursor, Aider, Copilot Agent, and native OpenAI/Anthropic agents.

**Do not duplicate content here. Extend `AGENTS.md` instead.**
