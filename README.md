# Inkharbor Email Assistant

Inkharbor's email assistant reads a user's inbox, drafts replies and files messages. It runs on the
Claude Agent SDK with its mail tools as an in-process MCP server, against a small local mailbox in
`fixtures/` (five emails and the addresses the user has written to), never a real inbox.

This is a demo for Academind's Claude Certified Developer course; the concepts are the same in any
language Anthropic's SDKs serve.

## Run it

You need [uv](https://docs.astral.sh/uv/) and your own Claude API key in `ANTHROPIC_API_KEY`.

```sh
uv run inbox_agent.py "Sort today's mail and draft replies where needed."
```

`uv run replay.py` walks the malicious email in `fixtures/` through every layer.

Each tag in this repository is one step of the course's build lecture:
`git checkout step-1-before`, run it, then move on to the next tag.
`claude-5-6` is the finished assistant on Claude Sonnet 5.6.

## Keys

The code holds no key: `AsyncAnthropic()` and the Agent SDK read `ANTHROPIC_API_KEY` from the
environment at runtime. On your laptop that is your own key in your shell. In production a secret
manager (AWS Secrets Manager, Google Secret Manager, HashiCorp Vault) fills the variable when the
service starts. The key never goes into source code, client code, prompts or logs.

What the Claude Console holds for this service, set up by hand there:

- A service account key per service and environment, scoped to that environment's workspace, such as
  `inkharbor-staging-drafting` and `inkharbor-prod-drafting`, never a personal key
  (Handling API Keys, Workspace & Admin Keys).
- A monthly spend limit on each workspace, so a leaked staging key hits a wall without touching
  production (Spend Limits & Access Monitoring).
- Usage per key to spot a leak. Only a scheduled reporting job holds an Admin key, never this
  assistant (Workspace & Admin Keys).
- Rotation: create the new key, store it in the secret manager, disable the old key once nothing uses
  it, then delete it; every 90 days anyway (Rotating Keys).
