# PubNio agent skills

Skills that teach coding agents to publish and schedule social posts with
[PubNio](https://pubnio.com).

[![skills.sh](https://skills.sh/b/pubnio/agent-skills)](https://skills.sh/pubnio/agent-skills/pnio)

## Install

skills.sh:

```sh
npx skills add pubnio/agent-skills
```

Claude Code:

```sh
claude plugin marketplace add pubnio/agent-skills
claude plugin install pnio@pubnio
```

Any other agent: copy `skills/pnio/SKILL.md` to `.agents/skills/pnio/SKILL.md`
in your project, or to the skills directory your agent uses.

## What `pnio` does

`pnio` publishes to connected Facebook Pages, Instagram, TikTok, LinkedIn,
Pinterest, X, and YouTube destinations through one workspace. The skill covers:

- connecting with a workspace key or a browser login
- listing and health-checking destinations
- publishing to exact targets with an idempotency key
- reviewing drafts, validating, and scheduling
- retrying one failed destination and reconciling uncertain writes

## Connect

Hosted MCP server with OAuth: `https://pubnio.com/mcp`

CLI:

```sh
curl -fsSL https://pubnio.com/install.sh | sh
pnio auth login
```

SDKs: `npm i @pubnio/sdk` or `pip install pubnio`.

## Links

- Agents and MCP: https://pubnio.com/agents
- MCP guide: https://pubnio.com/docs/mcp/
- Docs: https://pubnio.com/docs/
- API reference: https://pubnio.com/api/v1/docs
- Pricing: https://pubnio.com/pricing

## Scope

This repository contains skill instructions only. Product source lives in a
private repository. Report issues with the skill in this repository.
