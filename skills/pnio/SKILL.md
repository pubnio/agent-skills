---
name: pnio
description: Publish and schedule social posts from an agent with the PubNio CLI.
---

# PubNio CLI

`pnio` publishes to connected Facebook Pages, Instagram, TikTok, LinkedIn,
Pinterest, X, and YouTube destinations through one workspace.

## Connect

Use the hosted API with a workspace key:

```sh
export PUBNIO_BASE_URL=https://pubnio.com
export PUBNIO_WORKSPACE_ID="<workspace-id>"
export PUBNIO_API_KEY="<key>"
```

`pnio` defaults to `https://pubnio.com`. Use `pnio auth login` for a browser
session instead of a key.

## Check destinations

```sh
pnio integrations list
pnio integrations health
```

Read the `accountId` and `provider` for each ready account. A destination that is
disabled or unhealthy cannot receive a publish.

## Publish in one call

Create and submit from JSON so exact targets are included:

```sh
pnio posts create --file - --idempotency-key "$(uuidgen)" <<'JSON'
{
  "text": "Release notes are live.",
  "targets": [
    { "accountId": "<facebook-page-id>", "provider": "facebook", "placement": "feed" },
    { "accountId": "<instagram-id>", "provider": "instagram", "placement": "reel" }
  ]
}
JSON
```

Read per-destination outcomes with `pnio posts status <post-id>`;
`pnio posts wait <post-id>` blocks until every delivery settles.

## Advanced: review a draft first

A draft is a post with `isDraft: true`. Save, validate, then publish the saved
revision:

```sh
pnio posts create --draft --file draft.json
pnio posts validate <post-id>
pnio posts publish <post-id> --revision 1 --idempotency-key "$(uuidgen)"
```

Schedule instead of publishing now:

```sh
pnio posts publish <post-id> --revision 1 --at 2026-12-02T17:00:00Z
```

## Handle failures

- Retry only the failed destination: `pnio posts retry <post-id> <target-id>`.
- If a provider write may have succeeded but the response was lost, run
  `pnio posts reconcile <post-id> <target-id>` before retrying.
- Never republish a post whose provider receipt exists; `posts reconcile`
  rechecks the recorded receipt without publishing again.

## References

- Docs: https://pubnio.com/docs/
- API reference: https://pubnio.com/api/v1/docs
- OpenAPI: https://pubnio.com/api/v1/openapi
