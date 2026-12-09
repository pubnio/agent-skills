# PubNio plugin for Claude

Publish and schedule social posts to Facebook, Instagram, TikTok, LinkedIn, Pinterest, X, and YouTube from Claude, through PubNio's hosted MCP server (https://pubnio.com/mcp, OAuth sign-in).

## Install

```sh
claude plugin marketplace add pubnio/agent-skills
claude plugin install pnio@pubnio
```

## For reviewers

Create a free PubNio account at https://pubnio.com, create a workspace, and connect a social destination if you want to test publishing. Adding the plugin connects Claude to https://pubnio.com/mcp via OAuth. Try: "Which of my PubNio destinations are ready?" or "Validate this draft post for TikTok: ..." — draft/validate flows need no connected accounts. Privacy: https://pubnio.com/privacy · Terms: https://pubnio.com/terms · Docs: https://pubnio.com/docs/mcp/
