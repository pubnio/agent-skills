# PubNio agent skills

Skills that teach coding agents to publish and schedule social posts with
[PubNio](https://pubnio.com).

[![skills.sh](https://skills.sh/b/pubnio/agent-skills)](https://skills.sh/pubnio/agent-skills/pnio)

## Why PubNio

PubNio is social publishing infrastructure for apps and AI agents.

- **$0 per connected account.** Unlimited accounts on every plan. Only confirmed
  publishes bill; drafts, schedules, preflight checks, and failed attempts are
  free.
- **Pricing that scales down.** Pay as you go is $0/month with 50 free
  confirmed publishes a month on the first workspace a person creates, then
  $20 per 1,000. Extra workspaces that person creates pay from the first
  publish. Pro is $29/month for 3,000, then $8 per 1,000. Platform is
  $149/month for 25,000, then $4 per 1,000.
- **Seven networks, one workspace.** Facebook Pages, Instagram, TikTok,
  LinkedIn, Pinterest, X, and YouTube, with post analytics for Facebook,
  Instagram, and TikTok.
- **Agent-native surfaces.** Hosted MCP with OAuth at
  https://pubnio.com/mcp, REST API, TypeScript and Python SDKs, and the `pnio`
  CLI.
- **Delivery safety.** Preflight validation, idempotency keys, per-destination
  retries, reconcile for uncertain writes, and HMAC-SHA256 signed webhooks.
- **No X markup.** X API fees pass through at exact provider cost.

Current rates: https://pubnio.com/pricing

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

Hosted MCP server with OAuth: https://pubnio.com/mcp

CLI and SDK install paths: https://pubnio.com/docs/quickstart/

## For reviewers

Create a free PubNio account at https://pubnio.com (public sign-up opening
soon), create a workspace, connect a destination (for example a Facebook
Page or Instagram account), then add the hosted MCP server
https://pubnio.com/mcp and sign in with OAuth when prompted.

Safe test prompts that publish nothing:

- "List my connected destinations and check which are healthy."
- "Draft a post for my connected destinations and validate it. Do not
  publish it."

Only confirmed publishes bill; drafts, schedules, preflight checks, and
failed attempts are free. See the [MCP docs](https://pubnio.com/docs/mcp/),
[Privacy Policy](https://pubnio.com/privacy), and
[Terms of Service](https://pubnio.com/terms).

## Links

- Pricing: https://pubnio.com/pricing
- Platforms: https://pubnio.com/platforms
- Agents and MCP: https://pubnio.com/agents
- Docs: https://pubnio.com/docs/
- API reference: https://pubnio.com/api/v1/docs

## Listings

- Official MCP Registry: `com.pubnio/pubnio`
- Glama: https://glama.ai/mcp/connectors/com.pubnio/pubnio
- Plug and Ship: https://plugandship.dev/p/pubnio

## ChatGPT plugin package

The portable package at this repo's root (`plugin.json` + `mcp.json` +
`skills/pnio/` + `assets/icon.png`) is the exact ZIP submitted to OpenAI.
Rebuild it (validates review test cases, URLs, and MCP auth) with:

`python3 scripts/build_openai_plugin.py` → `dist/pubnio-plugin.zip`

Review credentials are entered only in OpenAI's portal, never in this repo.

Updating after publication:

1. MCP tool/instruction changes (in the PubNio monorepo) need no new ZIP:
   open the plugin in the OpenAI portal → MCPs → Rescan.
2. Metadata, skill, or asset changes: bump the patch version and rebuild —
   `python3 scripts/build_openai_plugin.py --bump` — then in the portal:
   Plugins → PubNio → Upload new version → upload `dist/pubnio-plugin.zip`,
   wait for checks, and publish/submit the new version.
3. Never edit a submitted ZIP by hand; the repo is the source.

## Scope

This repository contains skill instructions only. Product source lives in a
private repository. Report issues with the skill in this repository.
