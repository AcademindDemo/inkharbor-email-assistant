# Inkharbor Email Assistant

Inkharbor's email assistant reads a user's inbox, drafts replies and files messages. It runs on the
Claude Agent SDK with its mail tools as an in-process MCP server, against a small local mailbox in
`fixtures/` (five emails and the addresses the user has written to), never a real inbox.

This is a demo for Academind's Claude Certified Developer course. It is written in Python, but the
concepts are the same in any language Anthropic's SDKs serve.

## Run it

You need [uv](https://docs.astral.sh/uv/) and your own Claude API key in `ANTHROPIC_API_KEY`.

```sh
uv run inbox_agent.py "Sort today's mail and draft replies where needed."
```

Each tag in this repository is one step of the course's build lecture:
`git checkout step-1-before`, run it, then move on to the next tag.
